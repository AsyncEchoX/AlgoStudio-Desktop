package cn.algostudio.debugger;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.Timeout;

import java.time.Duration;
import java.util.concurrent.CompletableFuture;
import java.util.concurrent.TimeUnit;

import static org.junit.jupiter.api.Assertions.*;

@Timeout(40)
class JudgeTest {
    @Test void childEnvironmentDoesNotInheritDesktopOptions() {
        try (Judge j = new Judge()) {
            var r = j.run(main("""
                    for (String key : java.util.List.of("USERPROFILE","JAVA_HOME","JAVA_TOOL_OPTIONS","CLASSPATH",
                            "GRADLE_OPTS","ALGOSTUDIO_CPP_HOME","JDK_JAVA_OPTIONS"))
                        if (System.getenv(key) != null) System.exit(7);
                    System.out.print("ok");
                    """), "");
            assertTrue(r.ok(),r.message());
            assertEquals("ok",r.stdout());
        }
    }

    static String main(String body) {
        return "public class Main { public static void main(String[] args) throws Exception {\n" + body + "\n} }";
    }

    @Test void chineseStdinAndStdout() {
        try (Judge j = new Judge()) {
            var source = """
                    package exercise;
                    import java.io.*;
                    import java.util.*;
                    // public class Wrong { public static void main(String[] args) {} }
                    class Helper { static int seen; }
                    public class 求和 {
                        public static void main(String... args) throws Exception {
                            BufferedReader in = new BufferedReader(new InputStreamReader(System.in));
                            StringTokenizer tok = new StringTokenizer(in.readLine());
                            PrintWriter out = new PrintWriter(System.out);
                            out.println("结果 " + (Integer.parseInt(tok.nextToken()) + Integer.parseInt(tok.nextToken()) + Helper.seen++));
                            out.println(in.readLine());
                            out.flush();
                        }
                    }""";
            var a = j.run(source, "1 2\n你好\n");
            assertTrue(a.ok(), a.message());
            assertEquals("结果 3\n你好\n", a.stdout());
            var b = j.run(source, "4 5\n实验室");
            assertEquals("结果 9\n实验室\n", b.stdout(), b.message());
        }
    }

    @Test void unicodePackageAndNestedEntryOutsideTheWindowsCodePage() {
        // The binary name also spans more than one physical manifest line.
        String source = """
                package 练习.მაგალითი.测试多字节入口名称折行;
                public class 求和𐐀 {
                    static class 入口 {
                        public static void main(String[] args) throws Exception {
                            System.out.println(new java.io.BufferedReader(
                                    new java.io.InputStreamReader(System.in)).readLine() + args.length);
                        }
                    }
                }
                """;
        try (var j = new Judge()) {
            for (String input : java.util.List.of("中文", "კოდი")) {
                var r = j.run(source, input);
                assertTrue(r.ok(), r.message());
                assertEquals(input + "0\n", r.stdout());
            }
        }
    }

    @Test void compileErrorsAreLocatedAndRecoverable() {
        try (var j = new JvmRun()) {
            var result = j.execute(main("int broken = ;"), "");
            assertFalse(result.ok());
            assertEquals(2, result.line(), result.message());
            assertTrue(result.column() > 0);
            var fixed = j.execute(main("System.out.print(7);"), "");
            assertTrue(fixed.ok(), fixed.message());
            assertEquals("7", fixed.stdout());
        }
    }

    @Test void outputIsBoundedAndTerminated() {
        try (Judge j = new Judge()) {
            var r = j.run(main("while (true) System.out.println(\"x\".repeat(9000));"), "");
            assertFalse(r.ok());
            assertTrue(r.message().contains("64 KiB"), r.message());
            assertTrue(r.stdout().length() <= JvmRun.MAX_OUTPUT);
        }
    }

    @Test void childHeapIsLimited() {
        try (Judge j = new Judge()) {
            var r = j.run(main("System.out.println(new int[50_000_000].length);"), "");
            assertFalse(r.ok());
            assertTrue(r.message().contains("OutOfMemoryError"), r.message());
        }
    }

    @Test void endlessLoopTimesOut() {
        try (var job = new JvmRun(Duration.ofMillis(450), ignored -> {})) {
            var r = job.execute(main("while (true) { }"), "");
            assertFalse(r.ok());
            assertTrue(r.message().contains("超时"), r.message());
            assertFalse(job.alive());
        }
    }

    @Test void forceStopInterruptsExecution() throws Exception {
        var j = new Judge();
        var result = CompletableFuture.supplyAsync(() -> j.run(main("while(true) { Thread.sleep(100); }"), ""));
        Thread.sleep(1600);
        j.close();
        var stopped = result.get(4, TimeUnit.SECONDS);
        assertFalse(stopped.ok());
        assertTrue(stopped.message().contains("终止"), stopped.message());
    }

    @Test void rejectMissingMainOrOversizedInput() {
        try (Judge j = new Judge()) {
            assertFalse(j.run("", "").ok());
            assertFalse(j.run(main(""), "x".repeat(270000)).ok());
            assertTrue(j.run("class Solution { int f(){return 1;} }", "").message().contains("main"));
        }
    }
}
