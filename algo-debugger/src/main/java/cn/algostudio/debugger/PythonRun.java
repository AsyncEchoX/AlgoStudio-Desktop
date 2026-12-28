package cn.algostudio.debugger;

import cn.algostudio.core.PythonRuntime;
import java.io.*;
import java.nio.charset.StandardCharsets;
import java.nio.file.*;
import java.time.Duration;
import java.util.*;
import java.util.function.Consumer;

import static cn.algostudio.debugger.JvmRun.*;

/** One fresh script, working directory and isolated bundled interpreter per run. */
final class PythonRun extends ToolProcess {
    PythonRun() { this(NORMAL, ignored -> {}); }
    PythonRun(Duration timeout, Consumer<String> progress) {
        super("Python", timeout, progress);
    }

    Outcome prepare(String code, String input, boolean debug) throws IOException {
        live = false;
        if (cancelled()) return Outcome.error(reason());
        if (code == null || code.isBlank()) return Outcome.error("请输入可运行的 Python 源码。");
        if (code.getBytes(StandardCharsets.UTF_8).length > MAX_SOURCE) return Outcome.error("源码超过 256 KiB。");
        if (input != null && input.getBytes(StandardCharsets.UTF_8).length > MAX_INPUT)
            return Outcome.error("标准输入超过 256 KiB。");
        if (!PythonRuntime.available())
            return Outcome.error("找不到随应用提供的 Python 3.14。请检查 cpp/bin/python.exe。");
        bin = PythonRuntime.executable().getParent();
        root = ChildProcesses.ownWorkspace(Files.createTempDirectory("algostudio-python-"));
        if (code.startsWith("\uFEFF")) code = code.substring(1);
        Files.writeString(root.resolve("main.py"), code, StandardCharsets.UTF_8);
        String hook = debug ? resource("snapshot-packet.py") + "\n" + resource("python-trace.py") + "\n" : "";
        Files.writeString(root.resolve("studio-runtime.py"), hook + resource("python-runtime.py"), StandardCharsets.UTF_8);
        return null;
    }

    private List<String> command(boolean debug) {
        return List.of(bin.resolve("python.exe").toString(), "-I", "-B", "-S", "-u", "-X", "utf8",
                "studio-runtime.py", debug ? "debug" : "run");
    }

    Process startDebugger(String input) throws IOException {
        Process interpreter = debugProcess(command(true), input);
        // Keep diagnostics available even when the interpreter fails before redirecting stdio.
        capture.stderr = pump(interpreter.getErrorStream(), capture, true);
        return interpreter;
    }

    Outcome finishDebug(Process interpreter) throws InterruptedException {
        int exit = interpreter.waitFor();
        capture.stderr.join(1500);
        drain();
        return outcome(exit);
    }

    @Override public Outcome execute(String source, String input) {
        try {
            var error = prepare(source, input, false);
            if (error != null) return error;
            progress.accept("正在运行 Python 脚本");
            capture = new Capture();
            Process target = start(command(false), timeout);
            live = true;
            return outcome(communicate(target, capture, Objects.requireNonNullElse(input, "")));
        } catch (InterruptedException e) {
            cancel();
            Thread.currentThread().interrupt();
            return Outcome.error(reason());
        } catch (Exception failure) {
            return Outcome.error(cancelled() ? reason() : "无法启动 Python 解释器  " + failure.getMessage());
        } finally {
            close();
        }
    }

    @Override Outcome outcome(int exit) {
        var result = super.outcome(exit);
        if (result.ok() || cancelled() || root == null) return result;
        // Locations are emitted separately. Never infer a diagnostic from the student's text.
        Path location = root.resolve("studio.location");
        if (!Files.isRegularFile(location, LinkOption.NOFOLLOW_LINKS)) return result;
        try (var in = Files.newInputStream(location, LinkOption.NOFOLLOW_LINKS)) {
            String value = new String(in.readNBytes(48), StandardCharsets.US_ASCII);
            if (!value.matches("[SR] [0-9]{1,7} [0-9]{1,7}")) return result;
            String[] fields = value.split(" ");
            String message = fields[0].equals("S") ? "Python 语法错误" : "Python 运行出错";
            return new Outcome(false, result.stdout(), result.stderr(), message,
                    Integer.parseInt(fields[1]), Integer.parseInt(fields[2]));
        } catch (IOException ignored) { return result; }
    }
}
