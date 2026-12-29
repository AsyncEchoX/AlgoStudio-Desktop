package cn.algostudio.debugger;

import java.io.*;
import java.nio.ByteBuffer;
import java.nio.CharBuffer;
import java.nio.charset.CodingErrorAction;
import java.nio.charset.StandardCharsets;
import java.nio.file.*;
import java.time.Duration;
import java.util.*;
import java.util.concurrent.TimeUnit;
import java.util.concurrent.atomic.AtomicReference;
import java.util.function.Consumer;
import java.util.jar.Attributes;
import java.util.jar.JarOutputStream;
import java.util.jar.Manifest;

/** One owned working directory, no shell, bounded streams and separate compiler and application VMs. */
final class JvmRun implements ProgramRun {
    static final int MAX_OUTPUT = 64 * 1024;
    static final int MAX_SOURCE = 256 * 1024;
    static final int MAX_INPUT = 256 * 1024;
    static final int HEAP_MIB = 96;
    static final Duration NORMAL = Duration.ofSeconds(6);
    static final Duration DEBUG = Duration.ofSeconds(12);
    static final Duration PAUSED = Duration.ofMinutes(15);
    private static final Duration COMPILE = Duration.ofSeconds(18);
    private static final String JAVA = Path.of(System.getProperty("java.home"), "bin",
            File.separatorChar == '\\' ? "java.exe" : "java").toString();
    private final AtomicReference<String> stopReason = new AtomicReference<>();
    private volatile Process current;
    private volatile long deadline;
    private Path root;
    private String mainClass;
    private String cachedSource;
    private volatile Capture out;
    private volatile boolean launched;
    private final Consumer<String> progress;
    private final Duration timeout;

    record Outcome(boolean ok, String stdout, String stderr, String message, int line, int column) {
        static Outcome error(String message) { return new Outcome(false, "", "", message, 0, 0); }
        String details() { return stderr.isBlank() ? message : (message + "\n" + stderr).strip(); }
    }
    record Compilation(String main, Set<String> classes, Outcome error) {}

    JvmRun() { this(NORMAL, ignored -> {}); }
    JvmRun(Duration timeout, Consumer<String> progress) {
        this.timeout = timeout;
        this.progress = progress;
    }

    Compilation compile(String source, String stdin) throws Exception {
        launched = false;
        if (cancelled()) return failed(reason());
        if (source == null || source.isBlank()) return failed("请输入可运行的 Java 源码。");
        if (source.getBytes(StandardCharsets.UTF_8).length > MAX_SOURCE) return failed("源码超过 256 KiB，请缩短后再试。");
        if (stdin != null && stdin.getBytes(StandardCharsets.UTF_8).length > MAX_INPUT)
            return failed("标准输入超过 256 KiB，请缩短后再试。");
        if (!Files.isRegularFile(Path.of(JAVA))) return failed("缺少运行环境中的 bin/java。请重新解压完整便携版。");
        if (!source.equals(cachedSource)) {
            removeFolder();
            root = ChildProcesses.ownWorkspace(Files.createTempDirectory("algostudio-"));
            Files.createDirectory(root.resolve("classes"));
            Files.writeString(root.resolve("source.txt"), source, StandardCharsets.UTF_8);
            Path helper = Path.of(CompilerWorker.class.getProtectionDomain().getCodeSource().getLocation().toURI());
            var command = base("160");
            writeLauncher("compiler.jar", CompilerWorker.class.getName(), helper.toUri().toASCIIString());
            command.addAll(List.of("--add-modules=jdk.compiler", "-jar", "compiler.jar"));
            progress.accept("正在编译");
            start(command, "", COMPILE);
            Outcome result = finish();
            Files.delete(root.resolve("compiler.jar"));
            if (!result.ok()) return failed("编译失败  " + result.details());
            String stdout = normalise(result.stdout());
            if (stdout.startsWith("ERROR ")) {
                String[] location = stdout.lines().findFirst().orElseThrow().split(" ");
                var error = new Outcome(false, "", result.stderr(), "编译失败\n" + stdout.substring(stdout.indexOf('\n') + 1).strip(),
                        Integer.parseInt(location[1]), Integer.parseInt(location[2]));
                return new Compilation(null, Set.of(), error);
            }
            if (!stdout.startsWith("READY ")) return failed("编译器未返回有效结果。\n" + result.details());
            mainClass = stdout.substring(6).strip();
            writeLauncher("program.jar", mainClass, "classes/");
            cachedSource = source;
        }
        Path classes = root.resolve("classes");
        Set<String> names = new LinkedHashSet<>();
        try (var stream = Files.walk(classes)) {
            stream.filter(p -> p.toString().endsWith(".class")).forEach(p ->
                    names.add(classes.relativize(p).toString().replace(File.separatorChar, '.').replaceFirst("\\.class$", "")));
        }
        return new Compilation(mainClass, Set.copyOf(names), null);
    }

    private Compilation failed(String message) { return new Compilation(null, Set.of(), Outcome.error(message)); }

    // The JDK 21 Windows launcher can lose characters outside the system code page
    // in native command-line arguments, even with -Dfile.encoding=UTF-8. A manifest
    // stores the real binary name in UTF-8 and lets JDI stop in the original method.
    private void writeLauncher(String jar, String entry, String classPath) throws IOException {
        var manifest = new Manifest();
        var attributes = manifest.getMainAttributes();
        attributes.put(Attributes.Name.MANIFEST_VERSION, "1.0");
        attributes.put(Attributes.Name.MAIN_CLASS, entry);
        attributes.put(Attributes.Name.CLASS_PATH, classPath);
        try (var output = Files.newOutputStream(root.resolve(jar), StandardOpenOption.CREATE_NEW);
             var launcher = new JarOutputStream(output, manifest)) {
            launcher.finish();
        }
    }

    private static List<String> base(String maxMb) {
        return new ArrayList<>(List.of(JAVA, "-Xms8m", "-Xmx" + maxMb + "m", "-Xss1m",
                "-XX:MaxDirectMemorySize=32m", "-XX:MaxMetaspaceSize=128m", "-XX:+UseSerialGC",
                "-XX:ActiveProcessorCount=2", "-Dfile.encoding=UTF-8", "-Dstdout.encoding=UTF-8",
                "-Dstderr.encoding=UTF-8", "-Duser.language=zh", "-Duser.country=CN"));
    }

    void launch(String input, String debugAddress) throws IOException {
        var command = base(Integer.toString(HEAP_MIB));
        if (debugAddress != null) {
            if (!debugAddress.matches("127\\.0\\.0\\.1:[0-9]{1,5}")) throw new IOException("调试地址必须为本机回环地址。");
            command.add("-agentlib:jdwp=transport=dt_socket,server=n,suspend=y,address=" + debugAddress);
        }
        command.addAll(List.of("-jar", "program.jar"));
        progress.accept(debugAddress == null ? "正在运行" : "正在连接本地调试器");
        start(command, Objects.requireNonNullElse(input, ""), debugAddress == null ? timeout : DEBUG);
        launched = true;
    }

    private void start(List<String> command, String input, Duration limit) throws IOException {
        if (cancelled()) throw new InterruptedIOException(reason());
        renew(limit);
        Process child = ChildProcesses.start(command, root, Path.of(JAVA).getParent(), this::cancelled);
        current = child;
        if (cancelled()) ChildProcesses.terminate(child);
        Capture capture = new Capture();
        out = capture;
        capture.stdout = pump(child.getInputStream(), capture, false);
        capture.stderr = pump(child.getErrorStream(), capture, true);
        ChildProcesses.worker("stdin", () -> {
            try (OutputStream stream = child.getOutputStream()) {
                stream.write(input.getBytes(StandardCharsets.UTF_8));
            } catch (IOException ignored) { /* The program may finish without consuming its input. */ }
        });
        ChildProcesses.worker("deadline", () -> {
            try {
                while (child == current && child.isAlive()) {
                    if (System.nanoTime() - deadline >= 0 && child == current) {
                        stop("执行超时，已终止子 JVM。");
                        break;
                    }
                    child.waitFor(50, TimeUnit.MILLISECONDS);
                }
            } catch (InterruptedException e) { Thread.currentThread().interrupt(); }
        });
    }

    private Thread pump(InputStream stream, Capture capture, boolean error) {
        return ChildProcesses.worker(error?"stderr":"stdout", () -> {
            try (stream) {
                byte[] chunk = new byte[4096];
                int n;
                while ((n = stream.read(chunk)) >= 0) {
                    if (!capture.append(chunk, n, error)) {
                        stop("输出超过 64 KiB，已截断并终止子 JVM。");
                        break;
                    }
                }
            } catch (IOException ignored) { /* Forceful termination closes the pipe. */ }
        });
    }

    static final class Capture {
        private final ByteArrayOutputStream normal = new ByteArrayOutputStream();
        private final ByteArrayOutputStream errors = new ByteArrayOutputStream();
        Thread stdout, stderr;
        synchronized boolean append(byte[] bytes, int count, boolean error) {
            int available = MAX_OUTPUT - normal.size() - errors.size();
            (error ? errors : normal).write(bytes, 0, Math.min(available, count));
            return available >= count;
        }
        synchronized String normal() { return text(normal); }
        synchronized String errors() { return text(errors); }
        private static String text(ByteArrayOutputStream bytes) {
            if (bytes.size() == 0) return "";
            // A live update or the byte quota may stop halfway through a UTF-8 sequence.
            ByteBuffer input = ByteBuffer.wrap(bytes.toByteArray());
            CharBuffer output = CharBuffer.allocate(bytes.size());
            StandardCharsets.UTF_8.newDecoder().onMalformedInput(CodingErrorAction.REPLACE)
                    .onUnmappableCharacter(CodingErrorAction.REPLACE).decode(input, output, false);
            return normalise(output.flip().toString());
        }
    }

    static String normalise(String text) { return text.replace("\r\n", "\n"); }
    String stdout() { return out == null ? "" : out.normal(); }
    String stderr() { return out == null ? "" : out.errors(); }
    @Override public String currentOutput() {
        if (!launched || out == null) return "";
        var text = stdout();
        var errors = stderr();
        return errors.isEmpty() ? text : text + (text.isEmpty() ? "" : "\n") + "标准错误\n" + errors;
    }
    void renew(Duration duration) { deadline = System.nanoTime() + duration.toNanos(); }
    boolean cancelled() { return stopReason.get() != null; }
    String reason() { return stopReason.get(); }
    boolean alive() {
        Process child = current;
        return child != null && child.isAlive();
    }
    @Override public Optional<ProcessHandle> childHandle() {
        Process child = current;
        return child == null ? Optional.empty() : Optional.of(child.toHandle());
    }
    @Override public void cancel() { stop("已手动终止。"); }
    private void stop(String reason) {
        stopReason.compareAndSet(null, reason);
        Process p = current;
        if (p != null && p.isAlive()) ChildProcesses.terminate(p);
    }

    Outcome finish() throws InterruptedException {
        Process child = current;
        int exit = child.waitFor();
        Capture capture = out;
        capture.stdout.join(1500);
        capture.stderr.join(1500);
        current = null;
        boolean success = exit == 0 && !cancelled();
        String message = cancelled() ? reason() : success ? "运行完成" : "进程退出，返回码 " + exit;
        return new Outcome(success, capture.normal(), capture.errors(), message, 0, 0);
    }

    @Override public Outcome execute(String source, String input) {
        try {
            var prepare = compile(source, input);
            if (prepare.error() != null) return prepare.error();
            launch(input, null);
            return finish();
        } catch (InterruptedException interrupted) {
            cancel(); Thread.currentThread().interrupt();
            return Outcome.error("已停止运行。");
        } catch (Exception error) {
            return Outcome.error(cancelled() ? reason() : "启动失败  " + error.getMessage());
        }
    }

    @Override public void close() {
        Process child = current;
        if (child != null && child.isAlive()) {
            cancel();
            try { child.waitFor(1, TimeUnit.SECONDS); } catch (InterruptedException e) { Thread.currentThread().interrupt(); }
        }
        removeFolder();
    }
    private void removeFolder() {
        cachedSource = null;
        ChildProcesses.erase(root);
        root = null;
    }
}
