package cn.algostudio.debugger;

import cn.algostudio.core.Board;
import cn.algostudio.renderer.VisualBoard;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.Timeout;

import java.time.Duration;
import java.util.*;
import java.util.concurrent.*;

import static org.junit.jupiter.api.Assertions.*;

@Timeout(45)
class DebugSessionTest {
    private static final String DEMO = """
            public class Main {
                static int square(int a) {
                    int b = a * a;
                    return b;
                }
                public static void main(String[] args) {
                    int[] nums = {2, 4, 6};
                    int x = square(nums[0]);
                    nums[1] = x + 1;
                    System.out.println(nums[1]);
                }
            }
            """;
    private static final class Session implements AutoCloseable {
        final Queue<String> messages = new ConcurrentLinkedQueue<>();
        final BlockingQueue<DebugSnapshot> queue = new LinkedBlockingQueue<>();
        final DebugSession debug;
        final CompletableFuture<JvmRun.Outcome> done;
        Session(String source, Set<Integer> lines) {
            this(source, lines, JvmRun.PAUSED);
        }
        Session(String source, Set<Integer> lines, Duration pauseBudget) {
            debug = new DebugSession(messages::add, queue::offer, pauseBudget);
            debug.setBreakpoints(lines);
            done = CompletableFuture.supplyAsync(() -> debug.run(source, ""));
        }
        DebugSnapshot pause() throws Exception {
            for (int i = 0; i < 120; i++) {
                var frame = queue.poll(100, TimeUnit.MILLISECONDS);
                if (frame != null) return frame;
                if (done.isDone()) fail("Unexpected finish: " + done.get() + " " + messages);
            }
            return fail("No stop, last status " + messages);
        }
        void send(DebugSession.Command command) {
            assertTrue(debug.isPaused());
            assertTrue(debug.command(command));
        }
        @Override public void close() { debug.cancel(); }
    }

    @Test void unicodeEntryHitsTheStudentsActualSourceLines() throws Exception {
        String source = """
                package 算法.მაგალითი;
                public class 求和𐐀 {
                    public static void main(String[] args) {
                        int n = 21;
                        System.out.println(n * 2);
                    }
                }
                """;
        try (var session = new Session(source, Set.of(5))) {
            assertEquals(5, session.pause().line());
            session.send(DebugSession.Command.CONTINUE);
            var result = session.done.get(6, TimeUnit.SECONDS);
            assertTrue(result.ok(), result.details());
            assertEquals("42\n", result.stdout());
        }
    }

    @Test void stepIntoOverOutAndImmutableSnapshots() throws Exception {
        try (var session = new Session(DEMO, Set.of())) {
            var main = session.pause();
            assertTrue(session.debug.address().matches("127\\.0\\.0\\.1:\\d+"));
            assertEquals(7, main.line());
            session.send(DebugSession.Command.OVER);
            var before = session.pause();
            assertEquals(8, before.line());
            var nums = before.frames().getFirst().variables().get("nums");
            assertNotNull(nums);
            assertEquals("4", before.objects().get(nums.id()).items().get(1).text());
            session.send(DebugSession.Command.INTO);
            var square = session.pause();
            assertEquals(3, square.line());
            assertEquals(2, square.frames().size());
            assertEquals("2", square.frames().getFirst().variables().get("a").text());
            session.send(DebugSession.Command.OVER);
            var local = session.pause();
            assertEquals("4", local.frames().getFirst().variables().get("b").text());
            session.send(DebugSession.Command.OUT);
            var out = session.pause();
            assertEquals(1, out.frames().size());
            session.debug.setBreakpoints(Set.of(10));
            session.send(DebugSession.Command.CONTINUE);
            var after = session.pause();
            assertEquals(10, after.line());
            assertEquals("5", after.objects().get(nums.id()).items().get(1).text());
            assertEquals("4", before.objects().get(nums.id()).items().get(1).text());
            var drawn = new SnapshotBoard(after, after.frames().getFirst(), Set.of(), before, null).draw("", null);
            assertEquals(List.of(1),drawn.lanes().getFirst().active());
            session.send(DebugSession.Command.CONTINUE);
            var r = session.done.get(5, TimeUnit.SECONDS);
            assertTrue(r.ok(), r.message());
            assertEquals("5\n", r.stdout());
        }
    }

    @Test void cycleAliasesAndCollectionsAreReadWithoutToString() throws Exception {
        String source = """
                import java.util.*;
                public class Main {
                    static class ListNode { int val; ListNode next; public String toString(){throw new IllegalStateException();} }
                    static class TreeNode { int val; TreeNode left, right; }
                    public static void main(String[] args) {
                        ListNode head = new ListNode(); head.val = 3; head.next = head;
                        ListNode other = head;
                        TreeNode root = new TreeNode(); root.left = new TreeNode();
                        int[][] matrix = {{1,2},{3,4}};
                        ArrayList<Integer> list = new ArrayList<>(List.of(2, 3));
                        Deque<Integer> queue = new ArrayDeque<>(list); queue.offer(5);
                        Map<String,Integer> freq = new HashMap<>(); freq.put("算法", 7);
                        String message = "实验室";
                        System.out.println(message);
                    }
                }
                """;
        try (var session = new Session(source, Set.of(14))) {
            var stop = session.pause();
            assertEquals(14, stop.line());
            var vars = stop.frames().getFirst().variables();
            var objects = stop.objects();
            long head = vars.get("head").id();
            assertEquals(head, vars.get("other").id());
            assertEquals(head, objects.get(head).fields().get("next").id());
            assertEquals(DebugSnapshot.Kind.LIST_NODE, objects.get(head).kind());
            assertEquals(DebugSnapshot.Kind.TREE_NODE, objects.get(vars.get("root").id()).kind());
            var inner = objects.get(vars.get("matrix").id()).items().get(1);
            assertEquals("4", objects.get(inner.id()).items().get(1).text());
            assertEquals("3", objects.get(vars.get("list").id()).items().get(1).text());
            assertEquals("5", objects.get(vars.get("queue").id()).items().get(2).text());
            var entry = objects.get(vars.get("freq").id()).entries().getFirst();
            assertEquals("\"算法\"", entry.key().text());
            assertEquals("7", entry.value().text());
            assertEquals("\"实验室\"", vars.get("message").text());
            var canvas = new SnapshotBoard(stop, stop.frames().getFirst(), Set.of(), null, null);
            var graph = canvas.draw("", null).networks().stream().filter(n -> n.shape()== Board.Shape.LIST).findFirst().orElseThrow();
            int id = graph.nodes().getFirst().id();
            assertEquals(id,graph.pointers().get("head"));
            assertEquals(id,graph.pointers().get("other"));
            var click = canvas.relation(new VisualBoard.Selection(graph.name(), id, null, "3"));
            assertEquals(head,click.source());
            assertTrue(click.includes(vars.get("other").id()));
            var edge = canvas.relation(new VisualBoard.Selection(graph.name(), id, id, "next"));
            assertEquals(head,edge.source());
            assertEquals(head,edge.target());
            assertEquals("next",edge.field());
            var picked = new SnapshotBoard(stop,stop.frames().getFirst(),Set.of(),null,edge)
                    .draw("head", vars.get("head")).networks().getFirst();
            assertEquals(Board.Mark.ACTIVE,picked.edges().getFirst().mark());
            session.send(DebugSession.Command.CONTINUE);
            assertEquals("实验室\n", session.done.get(5, TimeUnit.SECONDS).stdout());
        }
    }

    @Test void programOutputIsCapturedBeforeEachNextStatement() throws Exception {
        String source = JudgeTest.main("for(int i=0; i<20; i++) {\nSystem.out.print(\"帧\" + i);\nSystem.err.print(\"错\" + i);\n}");
        try (var session = new Session(source, Set.of(3,4))) {
            StringBuilder out = new StringBuilder(), err = new StringBuilder();
            for (int i=0; i<20; i++) {
                var before = session.pause();
                assertEquals(3, before.line());
                assertEquals(out.toString(), before.stdout());
                assertEquals(err.toString(), before.stderr());
                session.send(DebugSession.Command.CONTINUE);
                out.append("帧").append(i);
                var between = session.pause();
                assertEquals(4, between.line());
                assertEquals(out.toString(), between.stdout());
                assertEquals(err.toString(), between.stderr());
                session.send(DebugSession.Command.CONTINUE);
                err.append("错").append(i);
            }
            var result = session.done.get(5,TimeUnit.SECONDS);
            assertEquals(out.toString(), result.stdout());
            assertEquals(err.toString(), result.stderr());
        }
    }

    @Test void stopWhilePausedTerminatesDebugger() throws Exception {
        try (var session = new Session(DEMO, Set.of(3))) {
            assertEquals(3, session.pause().line());
            session.debug.cancel();
            var outcome = session.done.get(5, TimeUnit.SECONDS);
            assertFalse(outcome.ok());
            assertFalse(session.debug.isAlive());
        }
    }

    @Test void globalsAndObjectFieldsShareOneIdentity() throws Exception {
        String source = """
                import java.io.*;
                public class Main {
                    static class Box { int[] arr; Box(int[] data){ arr=data; } }
                    static final int[] nums={7,6};
                    public static void main(String[] args) {
                        BufferedReader input=new BufferedReader(new InputStreamReader(System.in));
                        Box object=new Box(nums);
                        int[] alias=nums;
                        System.out.println(object.arr[1]);
                    }
                }
                """;
        try (var session = new Session(source, Set.of(9))) {
            var stop = session.pause();
            var vars = stop.frames().getFirst().variables();
            long id = vars.get("Main.nums").id();
            assertEquals(id, vars.get("alias").id());
            assertEquals(id, stop.objects().get(vars.get("object").id()).fields().get("arr").id());
            assertEquals("6", stop.objects().get(id).items().get(1).text());
            assertFalse(stop.truncated(), "Reader internals should not consume the inspection budget");
            session.send(DebugSession.Command.CONTINUE);
            assertEquals("6\n", session.done.get(5, TimeUnit.SECONDS).stdout());
        }
    }

    @Test void pausedSessionTimesOutWithoutUiInteraction() throws Exception {
        try (var session = new Session(DEMO, Set.of(3), Duration.ofMillis(650))) {
            assertEquals(3, session.pause().line());
            var handle = session.debug.childHandle().orElseThrow();
            var outcome = session.done.get(5, TimeUnit.SECONDS);
            assertFalse(outcome.ok());
            assertTrue(outcome.message().contains("超时"), outcome.message());
            assertFalse(handle.isAlive());
            assertFalse(session.debug.isPaused());
        }
    }

    @Test void continuingEndlessOutputStopsAtCombinedQuota() throws Exception {
        String body = """
                String part = "测".repeat(1400);
                System.out.print(part);
                System.out.flush();
                Thread.sleep(180);
                while (true) System.err.print(part);
                """;
        try (var session = new Session(JudgeTest.main(body), Set.of())) {
            session.pause();
            var handle = session.debug.childHandle().orElseThrow();
            session.send(DebugSession.Command.CONTINUE);
            var r = session.done.get(6, TimeUnit.SECONDS);
            assertFalse(r.ok());
            assertTrue(r.message().contains("64 KiB"),r.message());
            assertFalse(handle.isAlive());
            String captured = r.stdout() + r.stderr();
            assertFalse(r.stdout().isEmpty());
            assertFalse(r.stderr().isEmpty());
            assertEquals("测".repeat(JvmRun.MAX_OUTPUT / 3), captured);
        }
    }

    @Test void longStringAndArrayAreClippedWithoutLosingActualSize() throws Exception {
        String body = """
                String longValue="算法".repeat(10000);
                int[] longArray = new int[50000];
                System.out.println(longValue.length() + longArray.length);
                """;
        try (var session = new Session(JudgeTest.main(body), Set.of(4))) {
            var stop = session.pause();
            var vars = stop.frames().getFirst().variables();
            var text = stop.objects().get(vars.get("longValue").id());
            var array = stop.objects().get(vars.get("longArray").id());
            assertTrue(stop.truncated());
            assertEquals(20000,text.total());
            assertEquals("算",text.items().getFirst().text());
            assertEquals(50000,array.total());
            assertEquals(96,array.items().size());
            session.send(DebugSession.Command.CONTINUE);
            assertEquals("70000\n",session.done.get(5,TimeUnit.SECONDS).stdout());
        }
    }

    @Test void unhandledExceptionCanBeInspected() throws Exception {
        try (var session = new Session(JudgeTest.main("int x = 0;\nSystem.out.println(7 / x);"), Set.of(100))) {
            var stop = session.pause();
            assertTrue(stop.reason().contains("ArithmeticException"));
            assertEquals("0", stop.frames().getFirst().variables().get("x").text());
            session.send(DebugSession.Command.CONTINUE);
            var result = session.done.get(5, TimeUnit.SECONDS);
            assertFalse(result.ok());
            assertTrue(result.stderr().contains("ArithmeticException"));
        }
    }
}
