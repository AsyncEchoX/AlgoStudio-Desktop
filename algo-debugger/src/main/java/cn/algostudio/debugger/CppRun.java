package cn.algostudio.debugger;

import java.io.*;
import java.nio.ByteBuffer;
import java.nio.channels.FileChannel;
import java.nio.charset.StandardCharsets;
import java.nio.file.*;
import java.time.Duration;
import java.util.*;
import java.util.concurrent.TimeUnit;
import java.util.concurrent.atomic.AtomicReference;
import java.util.function.Consumer;
import java.util.regex.Pattern;

import static cn.algostudio.debugger.JvmRun.*;

/** Native C++20 compiler and process owner. The GDB front-end uses the same cancellation and limits. */
final class CppRun implements ProgramRun {
    private static final Duration COMPILE = Duration.ofSeconds(50);
    private static final Pattern DIAGNOSTIC = Pattern.compile(
            "(?m)^.*?main\\.cpp:(\\d+):(\\d+):\\s*(?:fatal )?error:");
    private final AtomicReference<String> stopped = new AtomicReference<>();
    private final Consumer<String> progress;
    private final Duration timeout;
    private volatile long deadline;
    private volatile Process current;
    private volatile Capture capture;
    private volatile boolean live;
    private Path root, home;
    private String cachedSource;
    private FileChannel stdout, stderr;
    private final ByteBuffer buffer = ByteBuffer.allocate(4096);

    CppRun() { this(NORMAL, ignored -> {}); }
    CppRun(Duration timeout, Consumer<String> progress) {
        this.timeout = timeout;
        this.progress = progress;
    }

    private static String resource(String name) throws IOException {
        try (var stream = CppRun.class.getResourceAsStream(name)) {
            if (stream == null) throw new IOException("缺少 C++ 运行组件 " + name);
            return new String(stream.readAllBytes(), StandardCharsets.UTF_8);
        }
    }

    /** A null return means compilation succeeded. */
    Outcome compile(String code, String input, boolean debugging) throws Exception {
        live = false;
        if (cancelled()) return Outcome.error(reason());
        if (code == null || code.isBlank()) return Outcome.error("请输入含 main 函数的 C++ 源码。");
        if (code.getBytes(StandardCharsets.UTF_8).length > MAX_SOURCE) return Outcome.error("源码超过 256 KiB。");
        if (input != null && input.getBytes(StandardCharsets.UTF_8).length > MAX_INPUT)
            return Outcome.error("标准输入超过 256 KiB。");
        if (!CppToolchain.available())
            return Outcome.error("缺少随应用提供的 C++20 工具链。请检查 cpp 目录中是否有 bin/g++.exe 和 bin/gdb.exe。");
        if (!debugging && code.equals(cachedSource)) return null;
        cachedSource = null;
        ChildProcesses.erase(root);
        root = ChildProcesses.ownWorkspace(CppToolchain.workspace(this::cancelled));
        home = CppToolchain.compilerHome(this::cancelled);
        if (cancelled()) return Outcome.error(reason());
        if (code.startsWith("\uFEFF")) code = code.substring(1);
        Files.writeString(root.resolve("main.cpp"), code, StandardCharsets.UTF_8);
        String bridge = resource("studio-runtime.cpp").replace("@REDIRECT@", debugging ? "1" : "0");
        Files.writeString(root.resolve("studio-runtime.cpp"), bridge, StandardCharsets.UTF_8);
        progress.accept("正在编译 C++20");
        List<String> command = new ArrayList<>(List.of(home.resolve("bin/g++.exe").toString(),
                "-std=c++20", "-no-canonical-prefixes", "-idirafter", home.resolve("include").toString(), "-L" + home.resolve("lib"),
                "-finput-charset=UTF-8", "-fexec-charset=UTF-8", "-fdiagnostics-color=never",
                "-fdiagnostics-column-unit=byte", "-fmax-errors=10", "-fmessage-length=0", "-O0"));
        // Retain statement boundaries for source-level stepping, including returns that have no copy instruction.
        if (debugging) command.addAll(List.of("-g", "-gdwarf-4", "-gstatement-frontiers", "-fno-omit-frame-pointer", "-fno-inline"));
        command.addAll(List.of("studio-runtime.cpp", "main.cpp", "-o", "student.exe"));
        Capture diagnostics = new Capture();
        Process compiler = start(command, COMPILE);
        int exit = communicate(compiler, diagnostics, "");
        if (cancelled()) return Outcome.error(reason());
        if (exit != 0) {
            String errors = (diagnostics.errors() + "\n" + diagnostics.normal()).strip();
            int line = 0, column = 0;
            var match = DIAGNOSTIC.matcher(errors);
            if (match.find()) {
                line = Integer.parseInt(match.group(1));
                int bytes = Integer.parseInt(match.group(2)) - 1;
                String sourceLine = code.lines().skip(Math.max(0, line - 1)).findFirst().orElse("");
                byte[] raw = sourceLine.getBytes(StandardCharsets.UTF_8);
                column = 1 + new String(raw, 0, Math.clamp(bytes, 0, raw.length), StandardCharsets.UTF_8).length();
            }
            if (errors.isEmpty()) errors = "g++ 退出，返回码 " + exit;
            return new Outcome(false, "", "", "C++ 编译失败\n" + errors, line, column);
        }
        if (!debugging) cachedSource = code;
        return null;
    }

    @Override public Outcome execute(String code, String input) {
        try {
            var error = compile(code, input, false);
            if (error != null) return error;
            progress.accept("正在运行 C++ 程序");
            capture = new Capture();
            Process target = start(List.of(root.resolve("student.exe").toString()), timeout);
            live = true;
            return outcome(communicate(target, capture, Objects.requireNonNullElse(input, "")));
        } catch (InterruptedException e) {
            cancel();
            Thread.currentThread().interrupt();
            return Outcome.error(reason());
        } catch (Exception failure) {
            return Outcome.error(cancelled() ? reason() : "无法启动 C++ 程序  " + failure.getMessage());
        }
    }

    private Process start(List<String> command, Duration budget) throws IOException {
        renew(budget);
        Process process = ChildProcesses.start(command, root, home.resolve("bin"), this::cancelled);
        current = process;
        if (cancelled()) ChildProcesses.terminate(process);
        Thread.startVirtualThread(() -> {
            try {
                while (process == current && process.isAlive()) {
                    if (System.nanoTime() - deadline >= 0 && process == current) {
                        stop("执行超时，已终止 C++ 子进程。");
                        break;
                    }
                    process.waitFor(50, TimeUnit.MILLISECONDS);
                }
            } catch (InterruptedException ex) { Thread.currentThread().interrupt(); }
        });
        return process;
    }

    private int communicate(Process process, Capture output, String input) throws InterruptedException {
        Thread out = pump(process.getInputStream(), output, false);
        Thread err = pump(process.getErrorStream(), output, true);
        Thread.startVirtualThread(() -> {
            try (var writer = process.getOutputStream()) { writer.write(input.getBytes(StandardCharsets.UTF_8)); }
            catch (IOException ignored) { }
        });
        int exit = process.waitFor();
        out.join(1500); err.join(1500);
        current = null;
        return exit;
    }

    private Thread pump(InputStream input, Capture output, boolean error) {
        return Thread.startVirtualThread(() -> {
            try (input) {
                byte[] chunk = new byte[4096];
                int n;
                while ((n = input.read(chunk)) >= 0) {
                    if (!output.append(chunk, n, error)) { overQuota(); break; }
                }
            } catch (IOException ignored) { }
        });
    }

    Process startDebugger(String input) throws IOException {
        Files.writeString(root.resolve("studio.in"), Objects.requireNonNullElse(input, ""), StandardCharsets.UTF_8);
        Files.writeString(root.resolve("studio.py"), resource("studio.py"), StandardCharsets.UTF_8);
        stdout = FileChannel.open(Files.createFile(root.resolve("studio.out")), StandardOpenOption.READ);
        stderr = FileChannel.open(Files.createFile(root.resolve("studio.err")), StandardOpenOption.READ);
        capture = new Capture();
        Process debugger = start(List.of(home.resolve("bin/gdb.exe").toString(),
                "--nx", "--quiet", "--interpreter=mi2",
                "--data-directory=" + home.resolve("share/gdb").toString().replace('\\', '/')), DEBUG);
        live = true;
        Thread.startVirtualThread(() -> {
            while (debugger == current && debugger.isAlive() && !cancelled()) {
                drain();
                try { Thread.sleep(12); }
                catch (InterruptedException e) { Thread.currentThread().interrupt(); break; }
            }
        });
        return debugger;
    }

    synchronized void drain() {
        if (stdout == null || stderr == null) return;
        try {
            readFile(stdout, false);
            readFile(stderr, true);
        } catch (IOException error) {
            if (!cancelled()) stop("无法读取 C++ 调试输出。");
        }
    }
    private void readFile(FileChannel stream, boolean error) throws IOException {
        int n;
        while ((n = stream.read(buffer.clear())) > 0) {
            if (!capture.append(buffer.array(), n, error)) { overQuota(); break; }
        }
    }
    private void overQuota() { stop("输出超过 64 KiB，已截断并终止 C++ 子进程。"); }

    void renew(Duration time) { deadline = System.nanoTime() + time.toNanos(); }
    boolean cancelled() { return stopped.get() != null; }
    String reason() { return stopped.get(); }
    String stdout() { return capture == null ? "" : capture.normal(); }
    String stderr() { return capture == null ? "" : capture.errors(); }

    Outcome outcome(int exit) {
        boolean success = exit == 0 && !cancelled();
        String message = cancelled() ? reason() : switch (exit) {
            case 0 -> "运行完成";
            case 0x0A510123 -> "C++ 进程无法设置内存限制，已终止。";
            case 0x0A510124 -> "调试输入输出初始化失败。";
            default -> "C++ 进程退出，返回码 " + exit;
        };
        return new Outcome(success, stdout(), stderr(), message, 0, 0);
    }

    @Override public String currentOutput() {
        if (!live) return "";
        String text = stdout(), errors = stderr();
        return errors.isEmpty() ? text : text + (text.isEmpty() ? "" : "\n") + "标准错误\n" + errors;
    }
    @Override public Optional<ProcessHandle> childHandle() {
        Process process = current;
        return process == null ? Optional.empty() : Optional.of(process.toHandle());
    }

    @Override public void cancel() { stop("已手动终止。"); }

    private void stop(String message) {
        stopped.compareAndSet(null, message);
        Process process = current;
        if (process != null && process.isAlive()) ChildProcesses.terminate(process);
    }

    @Override public void close() {
        Process process = current;
        if (process != null && process.isAlive()) {
            cancel();
            try { process.waitFor(1, TimeUnit.SECONDS); }
            catch (InterruptedException e) { Thread.currentThread().interrupt(); }
        }
        synchronized (this) {
            if (stdout != null) try { stdout.close(); } catch (IOException ignored) { }
            if (stderr != null) try { stderr.close(); } catch (IOException ignored) { }
            stdout = stderr = null;
        }
        current = null;
        cachedSource = null;
        ChildProcesses.erase(root);
        root = null;
    }
}
