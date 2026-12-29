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

import static cn.algostudio.debugger.JvmRun.*;

/** Shared native process lifetime, output quotas and debugger I/O for C++ and Python. */
abstract class ToolProcess implements ProgramRun {
    private final String language;
    private final AtomicReference<String> stopped = new AtomicReference<>();
    final Consumer<String> progress;
    final Duration timeout;
    private volatile long deadline;
    private volatile Process current;
    volatile Capture capture;
    volatile boolean live;
    Path root, bin;
    private FileChannel stdout, stderr;
    private final ByteBuffer buffer = ByteBuffer.allocate(4096);

    ToolProcess(String language, Duration timeout, Consumer<String> progress) {
        this.language = language;
        this.timeout = timeout;
        this.progress = progress;
    }

    final String resource(String name) throws IOException {
        try (var stream = ToolProcess.class.getResourceAsStream(name)) {
            if (stream == null) throw new IOException("缺少 " + language + " 运行组件 " + name);
            return new String(stream.readAllBytes(), StandardCharsets.UTF_8);
        }
    }

    final Process start(List<String> command, Duration budget) throws IOException {
        renew(budget);
        Process process = ChildProcesses.start(command, root, bin, this::cancelled);
        current = process;
        if (cancelled()) ChildProcesses.terminate(process);
        ChildProcesses.worker("deadline", () -> {
            try {
                while (process == current && process.isAlive()) {
                    if (System.nanoTime() - deadline >= 0 && process == current) {
                        stop("执行超时，已终止 " + language + " 子进程。");
                        break;
                    }
                    process.waitFor(50, TimeUnit.MILLISECONDS);
                }
            } catch (InterruptedException ex) { Thread.currentThread().interrupt(); }
        });
        return process;
    }

    final int communicate(Process process, Capture output, String input) throws InterruptedException {
        Thread out = pump(process.getInputStream(), output, false);
        Thread err = pump(process.getErrorStream(), output, true);
        ChildProcesses.worker("stdin", () -> {
            try (var writer = process.getOutputStream()) { writer.write(input.getBytes(StandardCharsets.UTF_8)); }
            catch (IOException ignored) { }
        });
        int exit = process.waitFor();
        out.join(1500); err.join(1500);
        current = null;
        return exit;
    }

    final Thread pump(InputStream input, Capture output, boolean error) {
        return ChildProcesses.worker(error?"stderr":"stdout", () -> {
            try (input) {
                byte[] chunk = new byte[4096];
                int n;
                while ((n = input.read(chunk)) >= 0) {
                    if (!output.append(chunk, n, error)) { overQuota(); break; }
                }
            } catch (IOException ignored) { }
        });
    }

    final Process debugProcess(List<String> command, String input) throws IOException {
        Files.writeString(root.resolve("studio.in"), Objects.requireNonNullElse(input, ""), StandardCharsets.UTF_8);
        stdout = FileChannel.open(Files.createFile(root.resolve("studio.out")), StandardOpenOption.READ);
        stderr = FileChannel.open(Files.createFile(root.resolve("studio.err")), StandardOpenOption.READ);
        capture = new Capture();
        Process debugger = start(command, DEBUG);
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
            if (!cancelled()) stop("无法读取 " + language + " 调试输出。");
        }
    }
    private void readFile(FileChannel stream, boolean error) throws IOException {
        int n;
        while ((n = stream.read(buffer.clear())) > 0) {
            if (!capture.append(buffer.array(), n, error)) { overQuota(); break; }
        }
    }
    private void overQuota() { stop("输出超过 64 KiB，已截断并终止 " + language + " 子进程。"); }

    void renew(Duration time) { deadline = System.nanoTime() + time.toNanos(); }
    boolean cancelled() { return stopped.get() != null; }
    String reason() { return stopped.get(); }
    String stdout() { return capture == null ? "" : capture.normal(); }
    String stderr() { return capture == null ? "" : capture.errors(); }

    Outcome outcome(int exit) {
        boolean success = exit == 0 && !cancelled();
        String message = cancelled() ? reason() : switch (exit) {
            case 0 -> "运行完成";
            case 0x0A510123 -> language + " 进程无法设置内存限制，已终止。";
            case 0x0A510124 -> "调试输入输出初始化失败。";
            default -> language + " 进程退出，返回码 " + exit;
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
        ChildProcesses.erase(root);
        root = null;
    }
}
