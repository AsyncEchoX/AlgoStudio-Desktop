package cn.algostudio.debugger;

import cn.algostudio.core.*;
import cn.algostudio.library.Catalog;
import cn.algostudio.library.PythonCatalog;

import java.io.*;
import java.nio.charset.StandardCharsets;
import java.nio.file.*;
import java.security.MessageDigest;
import java.util.*;
import java.util.concurrent.TimeUnit;
import java.util.stream.IntStream;

/**
 * Run the same built-in example in a direct CPython reference, the writing judge and
 * the laboratory debugger. No desktop, profile or learning database is opened.
 */
public final class PythonLabAudit {
    private static final String HEADER = String.join("\t", "lesson", "example", "source_sha256", "example_sha256",
            "lines", "events", "stops", "boards", "grids", "graphs", "deques", "truncated", "max_depth",
            "judge_ms", "debug_ms", "status");

    // Let callback assertions propagate past the debugger's normal process-error handler.
    private static final class AuditFailure extends AssertionError {
        AuditFailure(String code) { super(code); }
    }

    private static void require(boolean ok, String code) {
        if (!ok) throw new AuditFailure(code);
    }

    private static String digest(String value) throws Exception {
        return HexFormat.of().formatHex(MessageDigest.getInstance("SHA-256").digest(value.getBytes(StandardCharsets.UTF_8)));
    }

    private record Sample(String lesson, int number, String sourceDigest, String exampleDigest) {}

    private static Set<Sample> passed(Path previous) throws IOException {
        Set<Sample> result = new HashSet<>();
        try (var in = Files.newBufferedReader(previous)) {
            require(HEADER.equals(in.readLine()), "Incompatible report header");
            for (String text; (text = in.readLine()) != null;) {
                var row = text.split("\t", -1);
                if (row.length == 16 && row[15].equals("PASS"))
                    result.add(new Sample(row[0], Integer.parseInt(row[1]), row[2], row[3]));
            }
        }
        return result;
    }

    private static int[] reference(Path probe, String code, String input, String expected, int rows)
            throws IOException, InterruptedException {
        Path dir = ChildProcesses.ownWorkspace(Files.createTempDirectory("algostudio-py-audit-"));
        try {
            Files.writeString(dir.resolve("main.py"), code);
            Files.writeString(dir.resolve("sample.in"), input);
            Path python = PythonRuntime.executable();
            var cmd = List.of(python.toString(), "-I", "-B", "-S", "-u", "-X", "utf8",
                    probe.toString(), Integer.toString(rows));
            var process = ChildProcesses.start(cmd, dir, python.getParent(), () -> false);
            try {
                process.getOutputStream().close();
                discard(process.getInputStream());
                discard(process.getErrorStream());
                require(process.waitFor(12, TimeUnit.SECONDS), "PROBE_TIMEOUT");
                require(process.exitValue() == 0, "PROBE_EXIT_" + process.exitValue());
            } finally {
                if (process.isAlive()) {
                    ChildProcesses.terminate(process);
                    process.waitFor(1, TimeUnit.SECONDS);
                }
            }
            Path output = dir.resolve("sample.out");
            Path lines = dir.resolve("lines.txt");
            require(Files.size(output) <= JvmRun.MAX_OUTPUT && Files.readString(output).equals(expected), "PROBE_OUTPUT");
            require(Files.size(lines) > 0 && Files.size(lines) <= 8L * 1024 * 1024, "PROBE_LENGTH");
            return Arrays.stream(Files.readString(lines).split(" ")).mapToInt(Integer::parseInt).toArray();
        } finally {
            ChildProcesses.erase(dir);
        }
    }

    private static void discard(InputStream input) {
        Thread.startVirtualThread(() -> {
            try (input) { input.transferTo(OutputStream.nullOutputStream()); }
            catch (IOException ignored) { /* Termination can close the pipe. */ }
        });
    }

    private static final class Trial {
        int[] events = {};
        int distinct, stops, boards, grids, graphs, deques, truncated, depth;
        double judgeMs, debugMs;
        private DebugSnapshot last;
        private PythonSession session;

        private void onPause(DebugSnapshot current) {
            require(current.cause() == DebugSnapshot.Cause.BREAKPOINT, "PAUSE_" + current.cause());
            require(stops < events.length, "UNEXPECTED_STOP_" + current.line());
            require(current.number() == stops + 1, "MISNUMBERED_STOP");
            int wanted = events[stops++];
            require(wanted == current.line(), "STOP_" + stops + "_EXPECTED_" + wanted + "_GOT_" + current.line());
            depth = Math.max(depth, current.depth());
            if (current.truncated()) truncated++;
            var frame = current.frames().getFirst();
            Board board = new SnapshotBoard(current, frame, Set.of(), last, null).draw("", null);
            if (!board.equals(Board.EMPTY)) boards++;
            grids += board.grids().size();
            graphs += board.networks().size();
            deques += (int) board.lanes().stream().filter(l -> l.kind() == Board.Kind.DEQUE).count();
            last = current;
            require(session.command(DebugSession.Command.CONTINUE), "COMMAND_REJECTED");
        }

        void check(Path probe, Lesson lesson, Example example) throws Exception {
            String code = lesson.acm(), input = example.input() + "\n", expected = example.expected() + "\n";
            int rows = (int) lesson.solution().lines().count();
            events = reference(probe, code, input, expected, rows);
            distinct = (int) Arrays.stream(events).distinct().count();
            long start = System.nanoTime();
            try (var judge = new Judge(Language.PYTHON)) {
                var result = judge.run(code, input);
                require(result.ok(), "JUDGE_FAILED");
                require(result.stdout().equals(expected), "JUDGE_OUTPUT");
            }
            judgeMs = (System.nanoTime() - start) / 1e6;
            start = System.nanoTime();
            // Mark every solution line, including lines with no event. An extra or missing stop
            // is a failure, as is a repeated loop visit reported in the wrong order.
            try (var debug = new PythonSession(ignored -> {}, this::onPause)) {
                session = debug;
                debug.setBreakpoints(Set.copyOf(IntStream.rangeClosed(1, rows).boxed().toList()));
                var result = debug.run(code, input, false);
                require(result.ok(), "DEBUG_FAILED");
                require(result.stdout().equals(expected), "DEBUG_OUTPUT");
                require(debug.childHandle().isEmpty(), "ACTIVE_CHILD");
                require(stops == events.length, "MISSING_STOPS");
            }
            debugMs = (System.nanoTime() - start) / 1e6;
        }

        void write(PrintWriter report, Sample s, String status) {
            report.printf(Locale.ROOT, "%s\t%d\t%s\t%s\t%d\t%d\t%d\t%d\t%d\t%d\t%d\t%d\t%d\t%.2f\t%.2f\t%s%n",
                    s.lesson, s.number, s.sourceDigest, s.exampleDigest, distinct, events.length, stops,
                    boards, grids, graphs, deques, truncated, depth, judgeMs, debugMs, status);
            report.flush();
            require(!report.checkError(), "REPORT_WRITE_FAILED");
        }
    }

    public static void main(String[] args) throws Exception {
        Path probe = Path.of(args[0]).toAbsolutePath();
        String mode = args[2];
        Set<String> ids = args[3].equals("-") ? Set.of() : Set.copyOf(Arrays.asList(args[3].split(",")));
        int exampleNumber = Integer.parseInt(args[4]);
        Set<Sample> previous = args.length > 5 ? passed(Path.of(args[5])) : Set.of();
        require(PythonRuntime.available() && Files.isRegularFile(probe), "Runtime or probe missing");
        require(Set.of("First", "Remaining", "All").contains(mode), "Unknown audit mode");
        var lessons = Catalog.all().stream().filter(l -> ids.isEmpty() || ids.contains(l.id()))
                .map(l -> PythonCatalog.get(l.id())).toList();
        require(ids.isEmpty() || ids.size() == lessons.size(), "Unknown lesson ID");
        require(exampleNumber >= 0 && (exampleNumber == 0 || lessons.size() == 1
                && exampleNumber <= lessons.getFirst().examples().size()), "Unknown example number");

        long start = System.nanoTime();
        int checked = 0, failed = 0, skipped = 0, total = 0, events = 0, stops = 0, boards = 0, hits = 0;
        try (var report = new PrintWriter(Files.newBufferedWriter(Path.of(args[1]), StandardOpenOption.CREATE_NEW))) {
            report.println(HEADER);
            for (var lesson : lessons) {
                String sourceDigest = digest(lesson.acm());
                int first = exampleNumber > 0 ? exampleNumber : mode.equals("Remaining") ? 2 : 1;
                int limit = exampleNumber > 0 ? exampleNumber : mode.equals("First") ? 1 : lesson.examples().size();
                for (int i = first; i <= limit; i++) {
                    Example ex = lesson.examples().get(i - 1);
                    var key = new Sample(lesson.id(), i, sourceDigest, digest(ex.input() + "\0" + ex.expected()));
                    if (previous.contains(key)) { skipped++; continue; }
                    var trial = new Trial();
                    String status = "PASS";
                    try {
                        trial.check(probe, lesson, ex);
                    } catch (Exception | AssertionError error) {
                        failed++;
                        status = error instanceof AuditFailure ? error.getMessage() : error.getClass().getSimpleName();
                        System.err.printf("%s sample %d: %s%n", lesson.id(), i, status);
                    }
                    checked++;
                    events += trial.events.length;
                    stops += trial.stops;
                    boards += trial.boards;
                    hits += trial.distinct;
                    trial.write(report, key, status);
                }
                if (++total % 25 == 0)
                    System.out.printf(Locale.ROOT, "%d lessons, %d cases, %d stops, %d failures, %.1fs%n",
                            total, checked, stops, failed, (System.nanoTime() - start) / 1e9);
            }
        }
        System.out.printf(Locale.ROOT,
                "%d/%d passed, %d unchanged, %d covered lines summed per case, %d events, %d stops, %d nonempty boards, %.2fs%n",
                checked - failed, checked, skipped, hits, events, stops, boards, (System.nanoTime() - start) / 1e9);
        require(checked + skipped > 0, "No examples selected");
        if (failed > 0) System.exit(1);
    }
}
