package cn.algostudio.debugger;

import cn.algostudio.core.Language;
import cn.algostudio.core.PythonRuntime;
import org.junit.jupiter.api.*;

import java.nio.file.Files;
import java.time.Duration;
import java.util.concurrent.*;

import static org.junit.jupiter.api.Assertions.*;
import static org.junit.jupiter.api.Assumptions.assumeTrue;

@Timeout(30)
class PythonRunTest {
    @BeforeAll static void runtime() { assumeTrue(PythonRuntime.available(), "需要随包 Python 3.14"); }

    @Test void judgeUsesBundledPythonUtf8IsolatedEnvironmentAndFreshFiles() {
        String source = """
                import os, sys
                assert sys.version_info[:2] == (3, 14)
                assert sys.flags.isolated and sys.flags.no_site and sys.flags.utf8_mode
                assert sys.dont_write_bytecode and __name__ == "__main__"
                assert not any(x in os.environ for x in ('JAVA_HOME', 'USERPROFILE', 'ALGOSTUDIO_CPP_HOME'))
                with open("local.txt", "x") as f:
                    f.write("仅本轮可见")
                print("答案", input(), sum(map(int, sys.stdin.read().split())))
                """;
        try (Judge judge = new Judge(Language.PYTHON)) {
            var a = judge.run("\uFEFF" + source, "晴天 🌞\r\n1 2\n3");
            assertTrue(a.ok(), a.message());
            assertEquals("答案 晴天 🌞 6\n", a.stdout());
            var b = judge.run(source, "夜间\n-3 5");
            assertTrue(b.ok(), b.message());
            assertEquals("答案 夜间 2\n", b.stdout());
            var exit = judge.run("raise SystemExit(123)", "");
            assertFalse(exit.ok());
            assertEquals("Python 进程退出，返回码 123", exit.message());
        }
    }

    @Test void missingBundledRuntimeNeverFallsBackToPath() throws Exception {
        var empty = Files.createTempDirectory("algostudio-no-python-");
        String previous = System.getProperty("algostudio.cpp.home");
        try (var job = new PythonRun()) {
            System.setProperty("algostudio.cpp.home", empty.toString());
            var missing = job.execute("print(42)", "");
            assertFalse(missing.ok());
            assertTrue(missing.message().contains("python.exe"));
            assertTrue(job.childHandle().isEmpty());
        } finally {
            if (previous == null) System.clearProperty("algostudio.cpp.home");
            else System.setProperty("algostudio.cpp.home", previous);
            Files.deleteIfExists(empty);
        }
    }

    @Test void diagnosticsUseScriptAndUtf16EditorColumns() {
        try (var job = new PythonRun()) {
            String line = "值 = '😎'; if:";
            var syntax = job.execute("# 中文\n" + line + "\n    pass\n", "");
            assertFalse(syntax.ok());
            assertEquals(2, syntax.line(), syntax.details());
            assertEquals(line.indexOf("if") + 1, syntax.column());
            assertTrue(syntax.stderr().contains("SyntaxError"));
            assertFalse(syntax.stderr().contains("studio-runtime.py"), syntax.stderr());
            var runtime = job.execute("def f():\n    return int(input())\nf()\n", "x\n");
            assertFalse(runtime.ok());
            assertEquals(2, runtime.line(), runtime.details());
            assertTrue(runtime.stderr().contains("ValueError"));
            assertFalse(runtime.stderr().contains("studio-runtime.py"));
            var stderr = job.execute("import sys\nsys.stderr.write('提示\\n')\nprint('正常')", "");
            assertTrue(stderr.ok(), stderr.message());
            assertEquals("正常\n", stderr.stdout());
            assertEquals("提示\n", stderr.stderr());
        }
    }

    @Test void executionTimeMemoryAndCombinedOutputAreBounded() {
        try (var job = new PythonRun(Duration.ofMillis(750), ignore -> {})) {
            var timeout = job.execute("while True: pass", "");
            assertFalse(timeout.ok());
            assertTrue(timeout.message().contains("超时"), timeout.message());
            assertTrue(job.childHandle().isEmpty());
        }
        try (var job = new PythonRun()) {
            assertFalse(job.execute(" ", "").ok());
            assertFalse(job.execute("值".repeat(100_000), "").ok());
            assertFalse(job.execute("print(1)", "值".repeat(100_000)).ok());
            var memory = job.execute("""
                    try:
                        a = bytearray(300 * 1024 * 1024)
                    except MemoryError:
                        print("limit")
                    """, "");
            assertTrue(memory.ok(), memory.details());
            assertEquals("limit\n", memory.stdout());
            var flood = job.execute("print('雪' * 50000)", "");
            assertFalse(flood.ok());
            assertTrue(flood.message().contains("64 KiB"), flood.message());
            assertEquals("雪".repeat(JvmRun.MAX_OUTPUT / 3), flood.stdout());
        }
    }

    @Test void canCancelStudentProcessAndItsOwnChild() throws Exception {
        try (var job = new PythonRun()) {
            var pending = CompletableFuture.supplyAsync(() -> job.execute("""
                    import subprocess, sys, time
                    child = subprocess.Popen([sys.executable, "-I", "-B", "-S", "-c", "import time; time.sleep(12)"])
                    print("ready")
                    time.sleep(12)
                    """, ""));
            long end = System.nanoTime() + TimeUnit.SECONDS.toNanos(5);
            while (!pending.isDone() && !job.currentOutput().contains("ready") && System.nanoTime() < end)
                Thread.sleep(30);
            if (pending.isDone()) fail("Exited early: " + pending.get());
            var interpreter = job.childHandle().orElseThrow();
            var children = interpreter.descendants().toList();
            assertFalse(children.isEmpty(), job.currentOutput());
            job.cancel();
            var stopped = pending.get(5, TimeUnit.SECONDS);
            assertFalse(stopped.ok());
            assertTrue(stopped.message().contains("终止"));
            assertFalse(interpreter.isAlive());
            for (var child : children) assertFalse(child.isAlive());
        }
    }
}
