import com.sun.jdi.*;
import com.sun.jdi.event.*;
import com.sun.jdi.request.*;
import com.sun.source.tree.MethodTree;
import com.sun.source.util.JavacTask;
import com.sun.source.util.TreeScanner;
import com.sun.source.util.Trees;
import javax.tools.ToolProvider;
import java.io.*;
import java.nio.file.*;
import java.util.*;
import java.util.concurrent.TimeUnit;
import static java.nio.charset.StandardCharsets.UTF_8;

/**
 * Independent trace of released example sources, using the JDI in the packaged image.
 * Run from the verification harness in a private working directory, only with trusted code.
 */
public final class JavaLines {
    private static final Path CASES = Path.of("cases.tsv");
    private static final Map<String, String> packageToId = new HashMap<>();
    private static final Map<String, Set<Integer>> wanted = new HashMap<>();
    private record Header(String name, int brace, int end) {}
    private static final Map<String, List<Header>> declarations = new HashMap<>();
    private static String lesson;
    private static int sample;

    // A real breakpoint here tells the observer which sample is running.
    private static void mark(int index) {
        if (index < 0) throw new AssertionError();
    }

    /** Executed inside the debuggee. Each exported main reads its own standard input. */
    public static final class Replay {
        public static void main(String[] unused) throws Exception {
            PrintStream oldOut = System.out;
            InputStream oldIn = System.in;
            int index = 0;
            for (String row : Files.readAllLines(CASES)) {
                String[] item = row.split("\t");
                String file = item[0] + "-" + item[1];
                var text = new ByteArrayOutputStream();
                try (var stdout = new PrintStream(text, true, UTF_8);
                     var stdin = Files.newInputStream(Path.of(file + ".in"))) {
                    System.setIn(stdin);
                    System.setOut(stdout);
                    mark(index++);
                    Class<?> main = Class.forName(item[2] + ".Main");
                    main.getMethod("main", String[].class).invoke(null, (Object) new String[0]);
                } finally {
                    System.setIn(oldIn);
                    System.setOut(oldOut);
                }
                String actual = text.toString(UTF_8).replace("\r\n", "\n").stripTrailing();
                if (!actual.equals(Files.readString(Path.of(file + ".out")).replace("\r\n", "\n").stripTrailing()))
                    throw new AssertionError("Wrong answer in " + file);
            }
            Files.writeString(Path.of("answers.ok"), Integer.toString(index));
        }
    }
    private static String source(ReferenceType type) {
        String name = type.name();
        int cut = name.lastIndexOf('.');
        return cut < 0 ? null : packageToId.get(name.substring(0, cut));
    }
    // javac associates MethodEntry with the first bytecode, not the source header.
    // Locate that particular declaration independently, using javac's source positions.
    private static void parseHeaders() throws IOException {
        var compiler = ToolProvider.getSystemJavaCompiler();
        try (var files = compiler.getStandardFileManager(null, Locale.ROOT, UTF_8)) {
            var paths = packageToId.keySet().stream()
                    .map(k -> Path.of(k.substring(k.lastIndexOf('.') + 1), "Main.java")).toList();
            var task = (JavacTask)compiler.getTask(null, files, null, List.of("-proc:none"), null,
                    files.getJavaFileObjectsFromPaths(paths));
            var positions = Trees.instance(task).getSourcePositions();
            for (var unit : task.parse()) {
                String id = packageToId.get(unit.getPackageName().toString());
                var list = declarations.computeIfAbsent(id, x -> new ArrayList<>());
                var lines = unit.getLineMap();
                new TreeScanner<Void,Void>() {
                    @Override public Void visitMethod(MethodTree method, Void p) {
                        if (method.getBody() != null) {
                            int brace = (int)lines.getLineNumber(positions.getStartPosition(unit,method.getBody()));
                            int end = (int)lines.getLineNumber(positions.getEndPosition(unit,method.getBody()) - 1);
                            list.add(new Header(method.getName().toString(), brace, end));
                        }
                        return super.visitMethod(method, p);
                    }
                }.scan(unit, null);
            }
        }
    }
    private static void entry(PrintWriter out, MethodEntryEvent event) {
        String id = source(event.location().declaringType());
        int line = event.location().lineNumber();
        if (id == null || line < 1) return;
        String name = event.method().name();
        var eligible = declarations.get(id).stream().filter(h ->
                h.name.equals(name) && h.brace <= line && line <= h.end).toList();
        if (eligible.size() != 1) return;
        int header = eligible.get(0).brace;
        if (wanted.get(id).contains(header)) {
            if (!id.equals(lesson)) throw new IllegalStateException("Unexpected entry for " + id);
            out.println(id + "\t" + sample + "\t" + header + "\tmethod_entry");
        }
    }
    // javac often writes a single line number for an entire enhanced-for
    // header (iterator construction, hasNext and next). A breakpoint only
    // at the first index misses every actual return to the header.
    private static int signedInt(byte[] bytes, int at) {
        return (bytes[at] << 24) | ((bytes[at+1] & 255) << 16)
                | ((bytes[at+2] & 255) << 8) | (bytes[at+3] & 255);
    }
    private static int advance(byte[] code, int pc) {
        int op = code[pc] & 255;
        if (op == 170 || op == 171) {
            int base = (pc + 4) & ~3;
            if (op == 170) {
                int low = signedInt(code, base+4), high = signedInt(code, base+8);
                return base+12+4*(high-low+1);
            }
            return base+8+8*signedInt(code, base+4);
        }
        if (op == 196) return pc + ((code[pc+1] & 255) == 132 ? 6 : 4);
        int width = switch (op) {
            case 16,18,21,22,23,24,25,54,55,56,57,58,169,188 -> 2;
            case 17,19,20,132,153,154,155,156,157,158,159,160,161,162,163,164,
                    165,166,167,168,178,179,180,181,182,183,184,187,189,192,193,198,199 -> 3;
            case 197 -> 4;
            case 185,186,200,201 -> 5;
            default -> 1;
        };
        return pc+width;
    }
    private static Set<Location> positions(ReferenceType type) throws Exception {
        var found = new LinkedHashSet<>(type.allLineLocations());
        if (!type.virtualMachine().canGetBytecodes()) return found;
        for (var method : type.methods()) {
            if (method.isNative() || method.isAbstract() || method.isSynthetic()) continue;
            byte[] code = method.bytecodes();
            for (int pc=0; pc<code.length; pc=advance(code,pc)) {
                int op = code[pc] & 255;
                if (op != 167 && op != 200) continue;
                int offset = op == 167 ? ((code[pc+1] << 8) | (code[pc+2] & 255)) : signedInt(code,pc+1);
                if (offset >= 0) continue;
                Location target = method.locationOfCodeIndex(pc+offset);
                // Only real, breakable instructions with an actual source line.
                if (target != null && target.lineNumber() > 0) found.add(target);
            }
        }
        return found;
    }
    private static void install(ReferenceType type, EventRequestManager requests) throws Exception {
        if (type.name().equals("JavaLines")) {
            var marker = requests.createBreakpointRequest(type.methodsByName("mark").get(0).location());
            marker.putProperty("marker", true);
            marker.enable();
            return;
        }
        String id = source(type);
        if (id == null) return;
        Set<Location> positions;
        try {
            positions = positions(type);
        } catch (AbsentInformationException noLines) {
            // Lambda implementation classes created by the VM may have no source map.
            // Missing lines will still fail the per-case subsequence check.
            return;
        }
        for (Location point : positions) {
            if (wanted.get(id).contains(point.lineNumber())) {
                var bp = requests.createBreakpointRequest(point);
                bp.setSuspendPolicy(EventRequest.SUSPEND_EVENT_THREAD);
                bp.enable();
            }
        }
    }
    private static void hit(PrintWriter out, Location location, String kind) {
        String id = source(location.declaringType());
        int line = location.lineNumber();
        if (id != null && wanted.get(id).contains(line)) {
            if (!id.equals(lesson)) throw new IllegalStateException("Wrong sample for " + id + ":" + line);
            out.println(id + "\t" + sample + "\t" + line + "\t" + kind);
        }
    }
    public static void main(String[] unused) throws Exception {
        var cases = Files.readAllLines(CASES).stream().map(s -> s.split("\t")).toList();
        for (String[] c : cases) packageToId.put(c[2], c[0]);
        for (String row : Files.readAllLines(Path.of("expected.tsv"))) {
            String[] a = row.split("\t");
            wanted.computeIfAbsent(a[0], x -> new HashSet<>()).add(Integer.valueOf(a[4]));
        }
        parseHeaders();
        var launcher = Bootstrap.virtualMachineManager().defaultConnector();
        var options = launcher.defaultArguments();
        options.get("options").setValue("-cp . -Xmx320m -Dfile.encoding=UTF-8 -Dstdout.encoding=UTF-8 --add-modules=jdk.jdi");
        options.get("main").setValue("JavaLines$Replay");
        options.get("suspend").setValue("true");
        VirtualMachine vm = launcher.launch(options);
        Process child = vm.process();
        Thread errors = Thread.startVirtualThread(() -> {
            try { child.getErrorStream().transferTo(System.err); } catch (IOException ignored) { }
        });
        try (var out = new PrintWriter(Files.newBufferedWriter(Path.of("native.tsv")))) {
            var requests = vm.eventRequestManager();
            for (String filter : List.of("JavaLines", "courses.*")) {
                var prepare = requests.createClassPrepareRequest();
                prepare.addClassFilter(filter);
                prepare.enable();
            }
            var entries = requests.createMethodEntryRequest();
            entries.addClassFilter("courses.*");
            entries.addClassExclusionFilter("*.In");
            entries.addClassExclusionFilter("*.Main");
            entries.setSuspendPolicy(EventRequest.SUSPEND_EVENT_THREAD);
            entries.enable();
            var exits = requests.createMethodExitRequest();
            exits.addClassFilter("courses.*");
            exits.addClassExclusionFilter("*.In");
            exits.addClassExclusionFilter("*.Main");
            exits.setSuspendPolicy(EventRequest.SUSPEND_EVENT_THREAD);
            exits.enable();
            int next = 0;
            try {
                trace: for (;;) {
                    EventSet set = vm.eventQueue().remove(30_000);
                    if (set == null) throw new IOException("Debuggee made no progress");
                    for (Event event : set) {
                        if (event instanceof VMDeathEvent || event instanceof VMDisconnectEvent) break trace;
                        if (event instanceof ClassPrepareEvent ready) install(ready.referenceType(), requests);
                        if (event instanceof BreakpointEvent bp) {
                            if (bp.request().getProperty("marker") != null) {
                                int now = ((IntegerValue)bp.thread().frame(0).getArgumentValues().get(0)).value();
                                if (now != next++) throw new IllegalStateException("Missed case " + now);
                                lesson = cases.get(now)[0];
                                sample = Integer.parseInt(cases.get(now)[1]);
                            } else hit(out, bp.location(), "line");
                        }
                        if (event instanceof MethodEntryEvent begin) entry(out, begin);
                        if (event instanceof MethodExitEvent end) {
                            hit(out, end.location(), "return");
                            if (end.thread().frameCount() > 1)
                                hit(out, end.thread().frame(1).location(), "call_return");
                        }
                    }
                    set.resume();
                }
            } catch (VMDisconnectedException disconnected) {
                // The process exit code and final answer count are both checked below.
            }
            if (!child.waitFor(12, TimeUnit.SECONDS)) throw new IOException("Debuggee failed to exit");
            errors.join(2_000);
            if (child.exitValue() != 0 || next != cases.size()
                    || !Files.readString(Path.of("answers.ok")).equals(String.valueOf(next)) || out.checkError())
                throw new IOException("Trace ended at sample " + next + " / " + cases.size());
        } finally {
            if (child.isAlive()) child.destroyForcibly();
        }
    }
}
