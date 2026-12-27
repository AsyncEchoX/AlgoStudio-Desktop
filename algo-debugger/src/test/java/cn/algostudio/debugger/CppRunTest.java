package cn.algostudio.debugger;

import org.junit.jupiter.api.BeforeAll;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.Timeout;

import java.time.Duration;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.List;
import java.util.concurrent.*;

import static org.junit.jupiter.api.Assertions.*;
import static org.junit.jupiter.api.Assumptions.assumeTrue;

@Timeout(100)
class CppRunTest {
    @BeforeAll static void toolchain() { assumeTrue(CppToolchain.available(), "需要随包 C++ 工具链"); }

    static String main(String body) {
        return "#include <iostream>\n#include <vector>\n#include <string>\nint main(){\n"+body+"\n}\n";
    }

    @Test void cpp20StdinOutputAndRepeatCases() {
        String code = """
                #include <iostream>
                #include <vector>
                #include <ranges>
                #include <cstdlib>
                int main() {
                    if (std::getenv("JAVA_HOME") || std::getenv("USERPROFILE") || std::getenv("ALGOSTUDIO_CPP_HOME")
                        || std::getenv("CLASSPATH") || std::getenv("GRADLE_OPTS")) return 8;
                    int n;
                    std::cin >> n;
                    if (n == 123) return n;
                    int sum=0;
                    for (int x : std::views::iota(1, n+1)) sum+=x;
                    std::cout << "总计 " << sum << '\\n';
                    return 0;
                }
                """;
        try (Judge judge = new Judge(true)) {
            var a = judge.run(code, "4");
            assertTrue(a.ok(), a.message());
            assertEquals("总计 10\n", a.stdout());
            var b = judge.run(code, "6");
            assertTrue(b.ok(), b.message());
            assertEquals("总计 21\n", b.stdout());
            var exit = judge.run(code, "123");
            assertFalse(exit.ok());
            assertEquals("C++ 进程退出，返回码 123", exit.message());
        }
    }

    @Test void compilerUnderChinesePathResolvesRuntimeLibrariesAndUnlinksOnlyAlias() throws Exception {
        Path original = CppToolchain.home();
        Path privateDir = CppToolchain.workspace(() -> false);
        Path unicode = privateDir.resolve("课程 实验室");
        String previous = System.getProperty("algostudio.cpp.home");
        try {
            Path bin = original.resolve("bin");
            Process link = ChildProcesses.start(List.of(bin.resolve("python.exe").toString(),"-I","-B","-S","-c",
                    "import _winapi,sys; _winapi.CreateJunction(sys.argv[1],sys.argv[2])",
                    original.toString(), unicode.toString()), privateDir, bin, () -> false);
            try {
                assertTrue(link.waitFor(12, TimeUnit.SECONDS));
                assertEquals(0, link.exitValue());
            } finally { if (link.isAlive()) ChildProcesses.terminate(link); }
            assertTrue(Files.isSameFile(original, unicode));
            System.setProperty("algostudio.cpp.home", unicode.toString());
            Path checked = CppToolchain.compilerHome(() -> false);
            assertTrue(CppToolchain.ascii(checked));
            assertTrue(Files.isSameFile(original, checked));
            try (var job = new CppRun()) {
                var sample = job.execute(main("std::cout << 6 * 7;"), "");
                assertTrue(sample.ok(), sample.message());
                assertEquals("42", sample.stdout());
            }
            CppToolchain.releaseToolAliases();
            if (checked.getFileName().toString().equals("cpp") && !checked.equals(original)
                    && checked.getParent().getFileName().toString().startsWith("algostudio-cpp-"))
                assertFalse(Files.exists(checked.getParent()));
            assertTrue(Files.isRegularFile(original.resolve("bin/g++.exe")));
        } finally {
            if (previous == null) System.clearProperty("algostudio.cpp.home");
            else System.setProperty("algostudio.cpp.home", previous);
            CppToolchain.releaseToolAliases();
            Files.deleteIfExists(unicode);
            Files.deleteIfExists(privateDir);
        }
    }

    @Test void compileDiagnosticAndLexerUseSourcePositions() {
        String source = main("int 值 = ;");
        try (var job = new CppRun()) {
            var error = job.execute(source, "");
            assertFalse(error.ok());
            assertEquals(5, error.line(), error.message());
            assertEquals("int 值 = ;".indexOf(';')+1, error.column(), error.message());
        }
        String text="(R\"abc())abc\" + 1'234)";
        assertEquals(text.length()-1, new JavaTokens(text,true).pair(0));
    }

    @Test void executionLimitsMemoryTimeAndVolume() {
        try (var job = new CppRun(Duration.ofMillis(650), ignore -> {})) {
            var timeout = job.execute(main("while(true){}"),"");
            assertFalse(timeout.ok()); assertTrue(timeout.message().contains("超时"),timeout.message());
            assertTrue(job.childHandle().isEmpty());
        }
        try (Judge judge = new Judge(true)) {
            var memory = judge.run(main("try {std::vector<int> a(150000000); return 1;} catch(const std::bad_alloc&){std::cout<<\"limit\";}"),"");
            assertTrue(memory.ok(), memory.message());
            assertEquals("limit", memory.stdout());
        }
        try (Judge judge = new Judge(true)) {
            var tooMuch = judge.run(main("while(true) std::cout << std::string(16000, 'a');"), "");
            assertFalse(tooMuch.ok()); assertTrue(tooMuch.message().contains("64 KiB"), tooMuch.message());
            assertTrue(tooMuch.stdout().length() <= JvmRun.MAX_OUTPUT);
        }
    }

    @Test void canStopAnOwnedCppProcess() throws Exception {
        var job = new CppRun();
        try (job) {
            var future = CompletableFuture.supplyAsync(() -> job.execute(main("std::cout<<\"ready\"<<std::endl; while(true){}"),""));
            long end = System.nanoTime() + TimeUnit.SECONDS.toNanos(60);
            while (!future.isDone() && !job.currentOutput().contains("ready") && System.nanoTime()<end) Thread.sleep(30);
            if (future.isDone()) fail("Execution exited early: " + future.get());
            var child = job.childHandle().orElseThrow();
            job.cancel();
            var result = future.get(5,TimeUnit.SECONDS);
            assertFalse(result.ok());
            assertTrue(result.message().contains("终止"));
            assertFalse(child.isAlive());
        }
    }
}
