package cn.algostudio.debugger;

import org.junit.jupiter.api.BeforeAll;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.Timeout;
import org.junit.jupiter.api.io.TempDir;

import java.nio.file.Files;
import java.nio.file.Path;
import java.time.Duration;
import java.util.*;
import java.util.concurrent.*;

import static org.junit.jupiter.api.Assertions.*;
import static org.junit.jupiter.api.Assumptions.assumeTrue;

@Timeout(100)
class CppSessionTest {
    @BeforeAll static void toolchain() { assumeTrue(CppToolchain.available(), "需要随包 C++ 工具链"); }
    static final String EXAMPLE = """
            #include <iostream>
            int square(int x) {
                int b = x*x;
                return b;
            }
            int main() {
                int a[] = {3, 1, 5};
                int x = square(a[0]);
                a[1] = x+1;
                std::cout << "答案 " << a[1] << std::endl;
                return 0;
            }
            """;

    private static final class Session implements AutoCloseable {
        final BlockingQueue<DebugSnapshot> queue = new LinkedBlockingQueue<>();
        final CppSession debug;
        final CompletableFuture<JvmRun.Outcome> done;
        Session(String code, Set<Integer> lines, String input, boolean animate, Duration budget) {
            debug = new CppSession(ignore -> {}, queue::offer, budget);
            debug.setBreakpoints(lines);
            done = CompletableFuture.supplyAsync(() -> debug.run(code, input, animate));
        }
        Session(String code, Set<Integer> lines) { this(code,lines,"",false,JvmRun.PAUSED); }
        DebugSnapshot waitForPause() throws Exception {
            for (int i = 0; i < 650; i++) {
                var state = queue.poll(100,TimeUnit.MILLISECONDS);
                if (state != null) return state;
                if (done.isDone()) fail("Stopped before pause: " + done.get());
            }
            return fail("Missing GDB stop");
        }
        void send(DebugSession.Command action) { assertTrue(debug.command(action)); }
        @Override public void close() { debug.cancel(); }
    }

    @Test void realStepCommandsAndSourceBreakpoints() throws Exception {
        try (var s = new Session(EXAMPLE,Set.of())) {
            var first = s.waitForPause();
            assertEquals(DebugSnapshot.Cause.ENTRY,first.cause());
            assertEquals(7,first.line());
            assertFalse(first.frames().getFirst().variables().containsKey("a"));
            s.send(DebugSession.Command.OVER);
            var before = s.waitForPause();
            assertEquals(8,before.line());
            long array = before.frames().getFirst().variables().get("a").id();
            assertEquals("1",before.objects().get(array).items().get(1).text());
            s.send(DebugSession.Command.INTO);
            var method = s.waitForPause();
            assertEquals(3,method.line());
            assertEquals(2,method.frames().size());
            assertEquals("3",method.frames().getFirst().variables().get("x").text());
            assertFalse(method.frames().getFirst().variables().containsKey("b"));
            s.send(DebugSession.Command.OVER);
            var result = s.waitForPause();
            assertEquals(4,result.line());
            assertEquals("9",result.frames().getFirst().variables().get("b").text());
            s.send(DebugSession.Command.OUT);
            assertEquals(1,s.waitForPause().frames().size());
            s.debug.setBreakpoints(Set.of(10,11));
            s.send(DebugSession.Command.CONTINUE);
            var updated = s.waitForPause();
            assertEquals(DebugSnapshot.Cause.BREAKPOINT,updated.cause());
            assertEquals(10,updated.line());
            assertEquals("10",updated.objects().get(array).items().get(1).text());
            assertEquals("1",before.objects().get(array).items().get(1).text());
            assertEquals("",updated.stdout());
            s.send(DebugSession.Command.CONTINUE);
            var written = s.waitForPause();
            assertEquals(11,written.line());
            assertEquals("答案 10\n",written.stdout());
            s.send(DebugSession.Command.CONTINUE);
            var finish = s.done.get(8,TimeUnit.SECONDS);
            assertTrue(finish.ok(),finish.details());
            assertEquals(written.stdout(),finish.stdout());
        }
    }

    @Test void stlNodesAliasesArraysAndChineseInput() throws Exception {
        String code = """
                #include <bits/stdc++.h>
                struct ListNode { int val; ListNode* next; };
                struct TreeNode { int val; TreeNode *left, *right; };
                int countGlobal = 7;
                int main() {
                    std::string text;
                    std::getline(std::cin, text);
                    std::vector<int> nums{1,2,3};
                    std::vector<std::vector<int>> table{{3,4},{5,6}};
                    int matrix[][2]={{11,12},{21,22}};
                    std::array<int,3> ar{4,5,6};
                    std::map<std::string,int> freq{{text,7}};
                    std::unordered_map<int,int> hashed{{4,5}};
                    std::set<int> unique{5,4,5};
                    std::stack<int> stack; stack.push(11); stack.push(12);
                    std::queue<int> queue; queue.push(19);
                    std::priority_queue<int> heap; heap.push(3); heap.push(5);
                    std::list<int> linked{9,8}; std::forward_list<int> longList(145, 42);
                    std::deque<int> deque{6,1,4};
                    ListNode head{3,nullptr}; head.next=&head;
                    ListNode* alias=&head;
                    TreeNode child{8,nullptr,nullptr}, root{4,&child,nullptr};
                    std::cout << text << std::endl;
                    return 0;
                }
                """;
        try (var s = new Session(code,Set.of(23),"中文输入\n",false,JvmRun.PAUSED)) {
            var snap=s.waitForPause();
            assertEquals(23,snap.line());
            var vars=snap.frames().getFirst().variables();
            var objects=snap.objects();
            assertEquals("\"中文输入\"",vars.get("text").text());
            assertEquals("7",vars.get("::countGlobal").text());
            assertEquals("2",objects.get(vars.get("nums").id()).items().get(1).text());
            var row = objects.get(vars.get("table").id()).items().get(1);
            assertEquals("6",objects.get(row.id()).items().get(1).text());
            var cRow=objects.get(vars.get("matrix").id()).items().get(0);
            assertEquals("12",objects.get(cRow.id()).items().get(1).text());
            assertEquals("4",objects.get(vars.get("ar").id()).items().get(0).text());
            var freq=objects.get(vars.get("freq").id()).entries().getFirst();
            assertEquals("\"中文输入\"",freq.key().text());
            assertEquals("7",freq.value().text());
            var entry=objects.get(vars.get("hashed").id()).entries().getFirst();
            assertEquals("4",entry.key().text());
            assertEquals("5",entry.value().text());
            assertEquals(2,objects.get(vars.get("unique").id()).entries().size());
            assertEquals(DebugSnapshot.Kind.STACK,objects.get(vars.get("stack").id()).kind());
            assertEquals("12",objects.get(vars.get("stack").id()).items().getLast().text());
            assertEquals("19",objects.get(vars.get("queue").id()).items().getFirst().text());
            assertEquals("5",objects.get(vars.get("heap").id()).items().getFirst().text());
            assertEquals("9",objects.get(vars.get("linked").id()).items().getFirst().text());
            var longList = objects.get(vars.get("longList").id());
            assertEquals(96, longList.items().size());
            assertTrue(snap.truncated());
            var lane = new SnapshotBoard(snap, snap.frames().getFirst(), Set.of(), null, null)
                    .draw("longList", vars.get("longList")).lanes().getFirst();
            assertTrue(lane.name().contains("仅显示前 96 项") || lane.name().contains("96 / 145"),lane.name());
            assertEquals("4",objects.get(vars.get("deque").id()).items().getLast().text());
            long head=vars.get("head").id();
            assertEquals(head,vars.get("alias").id());
            assertEquals(DebugSnapshot.Kind.LIST_NODE,objects.get(head).kind());
            assertEquals(head,objects.get(head).fields().get("next").id());
            var tree=objects.get(vars.get("root").id());
            assertEquals(DebugSnapshot.Kind.TREE_NODE,tree.kind());
            assertEquals(vars.get("child").id(),tree.fields().get("left").id());
            assertEquals("nullptr",tree.fields().get("right").text());
            s.send(DebugSession.Command.CONTINUE);
            assertEquals("中文输入\n",s.done.get(6,TimeUnit.SECONDS).stdout());
        }
    }

    @Test void pauseWatchdogReapsDebuggerAndItsInferior() throws Exception {
        try (var s = new Session(EXAMPLE, Set.of(8), "",false,Duration.ofMillis(900))) {
            assertEquals(8,s.waitForPause().line());
            var handle=s.debug.childHandle().orElseThrow();
            var owned=handle.descendants().toList();
            assertFalse(owned.isEmpty());
            var result=s.done.get(5,TimeUnit.SECONDS);
            assertFalse(result.ok());
            assertTrue(result.message().contains("超时"),result.message());
            assertFalse(handle.isAlive());
            for(var child:owned) assertFalse(child.isAlive(),"program still running");
        }
    }

    @Test void startupWithBreakpointsAndOutputQuota() throws Exception {
        String code = CppRunTest.main("int a=1;\nwhile(true) std::cout << std::string(2000,'x');");
        try (var s = new Session(code,Set.of(6),"",true,JvmRun.PAUSED)) {
            assertEquals(5,s.waitForPause().line());
            s.send(DebugSession.Command.INTO);
            var hit=s.waitForPause();
            assertEquals(6,hit.line());
            assertEquals(DebugSnapshot.Cause.BREAKPOINT,hit.cause());
            s.debug.setBreakpoints(Set.of());
            s.send(DebugSession.Command.CONTINUE);
            var outcome=s.done.get(8,TimeUnit.SECONDS);
            assertFalse(outcome.ok());
            assertTrue(outcome.message().contains("64 KiB"),outcome.message());
            assertTrue(outcome.stdout().length()<=JvmRun.MAX_OUTPUT);
        }
    }

    @Test void unicodeWorkingPathAndStlReferenceParameter(@TempDir Path scratch) throws Exception {
        Path unicode = Files.createDirectory(scratch.resolve("算法 实验"));
        String previous = System.getProperty("algostudio.cpp.temp");
        System.setProperty("algostudio.cpp.temp",unicode.toString());
        try (var s = new Session(LabPane.CPP_EXAMPLE,Set.of(8),"7 2\n1 2 2 2 4 6 8\n",false,JvmRun.PAUSED)) {
            var stop=s.waitForPause();
            assertEquals(8,stop.line());
            assertEquals(2,stop.frames().size());
            var current=stop.frames().getFirst().variables();
            assertEquals("0",current.get("left").text());
            assertEquals("7",current.get("right").text());
            assertEquals("3",current.get("mid").text());
            long id=current.get("a").id();
            assertEquals(id,stop.frames().getLast().variables().get("a").id());
            assertEquals(7,stop.objects().get(id).total());
            s.debug.setBreakpoints(Set.of());
            s.send(DebugSession.Command.CONTINUE);
            var output=s.done.get(8,TimeUnit.SECONDS);
            assertEquals("1\n",output.stdout(),output.details());
            try (var remaining = Files.list(unicode)) {
                assertEquals(0, remaining.count(), "temporary executable or GDB log left behind");
            }
        } finally {
            if (previous == null) System.clearProperty("algostudio.cpp.temp"); else System.setProperty("algostudio.cpp.temp",previous);
        }
    }

    @Test void trappedArithmeticSignalLeavesInspectableSource() throws Exception {
        String code=CppRunTest.main("volatile int divisor=0;\nint value=99/divisor;\nreturn value;");
        try (var s=new Session(code,Set.of(6))) {
            assertEquals(6,s.waitForPause().line());
            s.debug.setBreakpoints(Set.of());
            s.send(DebugSession.Command.CONTINUE);
            var stop=s.waitForPause();
            assertEquals(DebugSnapshot.Cause.EXCEPTION,stop.cause());
            assertEquals(6,stop.line());
            assertEquals("0",stop.frames().getFirst().variables().get("divisor").text());
            s.debug.cancel();
            var result=s.done.get(5,TimeUnit.SECONDS);
            assertFalse(result.ok());
        }
    }

    @Test void noReadingFutureContainersAndPointersButLoopCounterRemainsVisible() throws Exception {
        String code = """
                #include <deque>
                struct Node { int value; Node *next; };
                int main() {
                    Node head{8,nullptr};
                    Node* cur = &head;
                    std::deque<int> q;
                    for (int i=0; i<2; ++i) {
                        q.push_back(i);
                    }
                    return q.size() == 2 ? 0 : 1;
                }
                """;
        try (var s = new Session(code, Set.of(5, 6, 7, 8))) {
            var atPointer = s.waitForPause();
            assertEquals(5, atPointer.line());
            assertFalse(atPointer.frames().getFirst().variables().containsKey("cur"));
            s.send(DebugSession.Command.CONTINUE);
            var atContainer = s.waitForPause();
            assertEquals(6, atContainer.line());
            var values = atContainer.frames().getFirst().variables();
            assertEquals(values.get("head").id(), values.get("cur").id());
            assertFalse(values.containsKey("q"));
            s.send(DebugSession.Command.CONTINUE);
            var atLoop = s.waitForPause();
            assertEquals(7, atLoop.line());
            var locals = atLoop.frames().getFirst().variables();
            assertEquals(0, atLoop.objects().get(locals.get("q").id()).total());
            assertFalse(locals.containsKey("i"));
            s.send(DebugSession.Command.CONTINUE);
            var body = s.waitForPause();
            assertEquals(8, body.line());
            assertEquals("0", body.frames().getFirst().variables().get("i").text());
            s.send(DebugSession.Command.INTO);
            var next = s.waitForPause();
            assertEquals(7, next.line());
            assertTrue(next.frames().getFirst().variables().containsKey("i"));
            s.debug.setBreakpoints(Set.of());
            s.send(DebugSession.Command.CONTINUE);
            assertTrue(s.done.get(8, TimeUnit.SECONDS).ok());
        }
    }
}
