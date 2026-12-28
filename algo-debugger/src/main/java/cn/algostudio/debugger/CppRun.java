package cn.algostudio.debugger;

import java.io.*;
import java.nio.charset.StandardCharsets;
import java.nio.file.*;
import java.time.Duration;
import java.util.*;
import java.util.function.Consumer;
import java.util.regex.Pattern;

import static cn.algostudio.debugger.JvmRun.*;

/** Native C++20 compiler and process owner. The GDB front-end uses the same cancellation and limits. */
final class CppRun extends ToolProcess {
    private static final Duration COMPILE = Duration.ofSeconds(50);
    private static final Pattern DIAGNOSTIC = Pattern.compile(
            "(?m)^.*?main\\.cpp:(\\d+):(\\d+):\\s*(?:fatal )?error:");
    private Path home;
    private String cachedSource;

    CppRun() { this(NORMAL, ignored -> {}); }
    CppRun(Duration timeout, Consumer<String> progress) {
        super("C++", timeout, progress);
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
        bin = home.resolve("bin");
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

    Process startDebugger(String input) throws IOException {
        String extension = resource("snapshot-packet.py") + "\n" + resource("studio.py");
        Files.writeString(root.resolve("studio.py"), extension, StandardCharsets.UTF_8);
        return debugProcess(List.of(home.resolve("bin/gdb.exe").toString(),
                "--nx", "--quiet", "--interpreter=mi2",
                "--data-directory=" + home.resolve("share/gdb").toString().replace('\\', '/')), input);
    }

    @Override public void close() {
        cachedSource = null;
        super.close();
    }
}
