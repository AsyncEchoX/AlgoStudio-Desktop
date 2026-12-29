package cn.algostudio.library;

import cn.algostudio.core.*;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.condition.EnabledIfSystemProperty;
import org.junit.jupiter.api.extension.AnnotatedElementContext;
import org.junit.jupiter.api.extension.ExtensionContext;
import org.junit.jupiter.api.io.TempDir;
import org.junit.jupiter.api.io.TempDirFactory;

import java.io.*;
import java.nio.file.*;
import java.util.*;
import java.util.concurrent.*;

import static java.nio.charset.StandardCharsets.UTF_8;
import static org.junit.jupiter.api.Assertions.*;

/**
 * Run with gradlew.bat :algo-library:test -PwithCpp=true --tests "*CppParityTest" --rerun-tasks.
 * Each process runs a batch of unrelated courses, each request gets a new Solution and input stream.
 * The report uses stable lesson ids, counts and seeds. It is independent of system paths and locale.
 */
@EnabledIfSystemProperty(named = "algostudio.cpp.runner", matches = ".+")
class CppParityTest {
    static final int RANDOM_CASES = 112;
    private static final int BATCH_SIZE = 28;
    static final long SEED = 0x7ABB2C19789954L;
    private static final HexFormat HEX = HexFormat.of();
    enum Kind { RANDOM, SAMPLE, BOUNDARY, UNICODE, EMPTY, REJECT, TEMPLATE }
    record Fixture(Kind kind, String input) {}
    record Check(int entry, String id, Kind kind, int number, String input, String expected) {
        String location() {
            return id + " " + kind + " #" + number + " 输入 " + input.replace('\n', '|');
        }
    }

    static Path buildDirectory() {
        return Path.of(System.getProperty("algostudio.cpp.runner")).toAbsolutePath().normalize().getParent().getParent();
    }

    /** Keep source, executables and test inputs away from both the user's working files and the report. */
    public static class Scratch implements TempDirFactory {
        @Override public Path createTempDirectory(AnnotatedElementContext context, ExtensionContext extension)
                throws IOException {
            Path root = Files.createDirectories(buildDirectory().resolve("tmp"));
            return Files.createTempDirectory(root, "cpp-parity-");
        }
    }

    @Test void fullProgramsMatchJavaAndTemplatesPassAllExamples(@TempDir(factory = Scratch.class) Path dir)
            throws Exception {
        Path home = Path.of(System.getProperty("algostudio.cpp.home")).toAbsolutePath().normalize();
        assertTrue(Files.isRegularFile(home.resolve("bin/g++.exe")), "完整构建需要 GCC 工具链");
        var courses = Catalog.all().stream().sorted(Comparator.comparing(Lesson::id)).toList();
        var fixtures = readFixtures();
        assertEquals(new HashSet<>(courses.stream().map(Lesson::id).toList()), fixtures.keySet(),
            "每门课都要有独立于内置样例的边界测试");
        Path file = Files.createDirectories(buildDirectory().resolve("reports/cpp-parity")).resolve("results.tsv");
        var totals = new int[Kind.values().length];
        var errors = new LinkedHashMap<String,String>();
        try (var report = Files.newBufferedWriter(file, UTF_8);
             var compiler = Executors.newSingleThreadExecutor()) {
            report.write("lesson\tseed\trandom\tsample\tboundary\tunicode\tempty\treject\ttemplate\tstatus\n");
            for (int first = 0; first < courses.size(); first += BATCH_SIZE) {
                var lessons = courses.subList(first, Math.min(courses.size(), first + BATCH_SIZE));
                Files.writeString(dir.resolve("parity.cpp"), translationUnit(lessons), UTF_8);
                // The compiler and the Java trace engine can work on the same batch independently.
                Future<Void> built = compiler.submit(() -> {
                    execute(home, dir, true);
                    return null;
                });
                var checks = new ArrayList<Check>();
                for (int i = 0; i < lessons.size(); i++) {
                    Lesson lesson = lessons.get(i);
                    appendChecks(checks, 2 * i, lesson, fixtures.get(lesson.id()));
                }
                try (var out = Files.newBufferedWriter(dir.resolve("input.txt"), UTF_8)) {
                    for (Check c : checks) {
                        out.write(c.entry + "\t" + HEX.formatHex(c.input.getBytes(UTF_8)) + "\n");
                    }
                }
                built.get();
                try {
                    execute(home, dir, false);
                } catch (AssertionError failure) {
                    // Each complete response is flushed, even if a later native assertion terminates the batch.
                    try (var rows = Files.lines(dir.resolve("output.txt"), UTF_8)) {
                        int completed = Math.toIntExact(rows.count());
                        if (completed < checks.size()) {
                            fail("C++ 进程在此处中止 " + checks.get(completed).location(), failure);
                        }
                    }
                    throw failure;
                }
                verify(lessons, checks, dir, report, totals, errors);
            }
            Files.write(file.resolveSibling("mismatches.txt"), errors.values(), UTF_8);
            assertTrue(errors.isEmpty(), () -> String.join("\n", errors.values()));
            int examples = courses.stream().mapToInt(l -> l.examples().size()).sum();
            assertEquals(courses.size() * RANDOM_CASES, totals[Kind.RANDOM.ordinal()]);
            assertEquals(examples, totals[Kind.SAMPLE.ordinal()]);
            assertEquals(examples, totals[Kind.TEMPLATE.ordinal()]);
            report.write("TOTAL\t" + SEED + columns(totals) + "\tPASS\n");
        }
    }

    static Map<String,List<Fixture>> readFixtures() throws IOException {
        var cases = new LinkedHashMap<String,List<Fixture>>();
        try (var input = CppParityTest.class.getResourceAsStream("cpp-parity.tsv")) {
            assertNotNull(input, "缺少 cpp-parity.tsv");
            for (String row : new String(input.readAllBytes(), UTF_8).lines().toList()) {
                if (row.isBlank() || row.startsWith("#")) continue;
                String[] cells = row.split("\t", -1);
                assertEquals(3, cells.length, row);
                Kind kind = Kind.valueOf(cells[1]);
                assertTrue(EnumSet.range(Kind.BOUNDARY, Kind.REJECT).contains(kind), row);
                String value = cells[2].replace('|', '\n').replace("\\s", " ");
                cases.computeIfAbsent(cells[0], k -> new ArrayList<>()).add(new Fixture(kind, value));
            }
        }
        return cases;
    }

    static long seed(String id) { return SEED + 4523917L * id.hashCode(); }

    static void appendChecks(List<Check> checks, int entry, Lesson lesson, List<Fixture> fixtures) {
        String id = lesson.id();
        var random = new Random(seed(id));
        for (int n = 1; n <= RANDOM_CASES; n++) {
            String input = RandomInputs.generate(id, random);
            checks.add(new Check(entry, id, Kind.RANDOM, n, input, oracle(lesson, input)));
        }
        int n = 0;
        for (Example example : lesson.examples()) {
            String input = example.input();
            String expected = oracle(lesson, input);
            assertEquals(example.expected(), expected, id + " " + input);
            checks.add(new Check(entry, id, Kind.SAMPLE, ++n, input, expected));
            checks.add(new Check(entry + 1, id, Kind.TEMPLATE, n, input, expected));
        }
        n = 0;
        for (Fixture f : fixtures) {
            String expected = null;
            if (f.kind == Kind.REJECT) {
                assertThrows(IllegalArgumentException.class, () -> lesson.algorithm().run(f.input), id + " " + f.input);
            } else {
                expected = oracle(lesson, f.input);
            }
            checks.add(new Check(entry, id, f.kind, ++n, f.input, expected));
        }
    }

    private static String oracle(Lesson lesson, String input) {
        String at = lesson.id() + " " + input.replace('\n', '|');
        Trace trace = assertDoesNotThrow(() -> lesson.algorithm().run(input), at);
        assertEquals(Op.OUTPUT, trace.last().op(), at);
        assertTrue(trace.last().stack().isEmpty(), at);
        return trace.result();
    }

    static String columns(int[] counts) {
        var s = new StringBuilder();
        for (int n : counts) s.append('\t').append(n);
        return s.toString();
    }

    private static void verify(List<Lesson> lessons, List<Check> checks, Path dir,
                               BufferedWriter report, int[] totals, Map<String,String> errors) throws IOException {
        var failed = new HashSet<String>();
        int[][] counts = new int[lessons.size()][totals.length];
        try (var answers = Files.newBufferedReader(dir.resolve("output.txt"), UTF_8)) {
            for (Check c : checks) {
                String line = answers.readLine();
                assertTrue(line != null && !line.isEmpty(), c::location);
                String text = new String(HEX.parseHex(line.substring(1)), UTF_8);
                boolean ok = c.kind == Kind.REJECT ? line.charAt(0) == '-'
                        : line.charAt(0) == '+' && c.expected.equals(text);
                if (!ok) {
                    failed.add(c.id);
                    String want = c.kind == Kind.REJECT ? "应拒绝" : c.expected;
                    errors.putIfAbsent(c.id + " " + c.kind, c.location() + " 预期 " + want
                            + " 实际 " + (line.charAt(0) == '+' ? "" : "异常 ") + text);
                }
                counts[c.entry / 2][c.kind.ordinal()]++;
                totals[c.kind.ordinal()]++;
            }
            assertNull(answers.readLine(), "C++ 测试程序多输出了数据");
        }
        for (int i = 0; i < lessons.size(); i++) {
            String id = lessons.get(i).id();
            report.write(id + "\t" + seed(id) + columns(counts[i]) + (failed.contains(id) ? "\tFAIL\n" : "\tPASS\n"));
        }
        report.flush();
    }

    /** Reuse the exported ACM helpers and adapters verbatim. Only the entry points are replaced. */
    private static String translationUnit(List<Lesson> lessons) {
        var code = new StringBuilder("#include <bits/stdc++.h>\nusing namespace std;\n");
        var helpers = new LinkedHashMap<String,String>();
        var entries = new StringJoiner(",\n");
        for (Lesson lesson : lessons) {
            String id = lesson.id();
            Lesson cpp = CppCatalog.get(id);
            String acm = cpp.acm();
            int solve = acm.indexOf("auto solve(In& in, Solution& s) {", cpp.solution().length());
            int main = acm.lastIndexOf("int main() {");
            assertTrue(solve > 0 && main > solve, id + " 缺少 ACM 入口");
            String io = acm.substring(cpp.solution().length(), solve).strip();
            String helper = helpers.computeIfAbsent(io, ignored -> {
                String name = "io_" + helpers.size();
                code.append("namespace ").append(name).append(" {\n").append(io).append("\n}\n");
                return name;
            });
            String adapter = acm.substring(solve, main);
            for (boolean compact : new boolean[]{false, true}) {
                String name = (compact ? "compact_" : "full_") + id.replace('-', '_');
                String body = compact ? cpp.template() : CppCatalog.unit(id).body();
                code.append("namespace ").append(name).append(" {\nusing namespace ").append(helper).append(";\n")
                    .append("#line ").append(compact ? 1 : 4).append(" \"").append(name).append(".cpp\"\n")
                    .append(body).append('\n').append(adapter)
                    .append("string run(istream& src) { In in(src); Solution s; return render(solve(in, s)); }\n}\n");
                entries.add("&" + name + "::run");
            }
        }
        return code.append("vector<string(*)(istream&)> entries = {\n").append(entries).append("\n};\n")
            .append(DISPATCH).toString();
    }

    // Framing both directions as hexadecimal keeps embedded newlines and UTF-8 out of text-mode I/O.
    private static final String DISPATCH = """
        int nibble(char c) { return c >= 'a' ? c - 'a' + 10 : c - '0'; }
        int main() {
            ios::sync_with_stdio(false);
            cin.tie(nullptr);
            string line;
            while (getline(cin, line)) {
                size_t p = line.find('\\t');
                auto run = entries.at(stoul(line.substr(0, p)));
                string input, answer;
                for (size_t i = p + 1; i + 1 < line.size(); i += 2)
                    input += char(nibble(line[i]) * 16 + nibble(line[i + 1]));
                istringstream source(input + '\\n');
                char status = '+';
                try { answer = run(source); }
                catch (const logic_error& e) { status = '-'; answer = e.what(); }
                catch (const overflow_error& e) { status = '-'; answer = e.what(); }
                catch (const exception& e) { status = '!'; answer = e.what(); }
                cout << status;
                constexpr char hex[] = "0123456789abcdef";
                for (unsigned char v : answer) cout << hex[v >> 4] << hex[v & 15];
                cout << endl;
            }
        }
        """;

    /** Use direct file redirection and a private scratch directory so no process inherits the developer's secrets. */
    private static void execute(Path home, Path dir, boolean compile) throws Exception {
        Path bin = home.resolve("bin");
        var process = new ProcessBuilder().directory(dir.toFile());
        Path log = dir.resolve(compile ? "compiler.log" : "runtime.log");
        if (compile) {
            process.command(bin.resolve("g++.exe").toString(), "-std=c++20", "-no-canonical-prefixes", "-O0",
                "-idirafter", home.resolve("include").toString(), "-L" + home.resolve("lib"),
                "-finput-charset=UTF-8", "-fexec-charset=UTF-8", "-fmax-errors=8",
                "parity.cpp", "-o", "parity.exe");
            process.redirectOutput(ProcessBuilder.Redirect.DISCARD);
        } else {
            process.command(dir.resolve("parity.exe").toString());
            process.redirectInput(dir.resolve("input.txt").toFile());
            process.redirectOutput(dir.resolve("output.txt").toFile());
        }
        process.redirectError(log.toFile());
        var env = process.environment();
        String windows = env.getOrDefault("SystemRoot", "C:\\Windows");
        env.clear();
        env.put("SystemRoot", windows);
        env.put("WINDIR", windows);
        env.put("TEMP", dir.toString());
        env.put("TMP", dir.toString());
        env.put("PATH", bin + ";" + windows + "\\System32;" + windows);
        var child = process.start();
        try {
            child.getOutputStream().close();
            assertTrue(child.waitFor(compile ? 240 : 60, TimeUnit.SECONDS),
                compile ? "C++ 对照程序编译超时" : "C++ 对照程序运行超时");
            if (child.exitValue() != 0) {
                String error = new String(Files.readAllBytes(log), UTF_8).replace('\\', '/')
                    .replace(home.toString().replace('\\', '/'), "<cpp>")
                    .replace(dir.toString().replace('\\', '/'), "<tmp>");
                fail((compile ? "编译" : "运行") + "失败 " + child.exitValue() + "\n" +
                    error.substring(0, Math.min(6000, error.length())));
            }
        } finally {
            if (child.isAlive()) {
                child.descendants().forEach(ProcessHandle::destroyForcibly);
                child.destroyForcibly().waitFor(10, TimeUnit.SECONDS);
            }
        }
    }
}
