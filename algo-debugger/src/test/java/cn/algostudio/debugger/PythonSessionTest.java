package cn.algostudio.debugger;

import cn.algostudio.core.PythonRuntime;
import org.junit.jupiter.api.*;

import java.time.Duration;
import java.util.*;
import java.util.concurrent.*;
import java.util.function.BiConsumer;

import static cn.algostudio.debugger.DebugSession.Command.*;
import static cn.algostudio.debugger.DebugSnapshot.*;
import static org.junit.jupiter.api.Assertions.*;
import static org.junit.jupiter.api.Assumptions.assumeTrue;

@Timeout(30)
class PythonSessionTest {
    @BeforeAll static void runtime() { assumeTrue(PythonRuntime.available(), "需要随包 Python 3.14"); }

    private record Trace(JvmRun.Outcome result, List<DebugSnapshot> states) {
        List<Integer> lines() { return states.stream().map(DebugSnapshot::line).toList(); }
        DebugSnapshot first() { return states.getFirst(); }
    }

    private Trace run(String source, String input, Set<Integer> stops, boolean entry,
                      BiConsumer<PythonSession, DebugSnapshot> action) {
        var states = new ArrayList<DebugSnapshot>();
        var active = new PythonSession[1];
        try (var session = new PythonSession(ignored -> {}, pause -> {
            states.add(pause);
            assertTrue(states.size() < 80, "Unexpected extra pauses");
            action.accept(active[0], pause);
            assertFalse(active[0].command(CONTINUE), "A pause consumes only one command");
        })) {
            active[0] = session;
            assertFalse(session.command(CONTINUE));
            session.setBreakpoints(stops);
            var result = session.run(source, input, entry);
            assertTrue(session.childHandle().isEmpty());
            return new Trace(result, states);
        }
    }

    private Trace once(String source, int line) {
        return run(source, "", Set.of(line), false, (session, state) -> {
            session.setBreakpoints(Set.of());
            assertTrue(session.command(CONTINUE));
        });
    }

    @Test void entryBreakStepIntoOverOutEditedBreakpointsAndHistory() {
        String source = """
                def twice(x):
                    y = x * 2
                    return y
                a = [1, 3, 5]
                print('前', end='')
                a[0] = twice(a[-1])
                a[1] = twice(a[0])
                print(sum(a))
                """;
        var trace = run(source, "", Set.of(6), true, (session, state) -> {
            DebugSession.Command next = switch (state.number()) {
                case 1 -> CONTINUE;
                case 2 -> {
                    session.setBreakpoints(Set.of(8));
                    yield INTO;
                }
                case 3 -> OVER;
                case 4 -> OUT;
                case 5 -> OVER;
                default -> CONTINUE;
            };
            assertTrue(session.command(next));
        });
        assertTrue(trace.result().ok(), trace.result().details());
        assertEquals(List.of(1, 6, 2, 3, 7, 8), trace.lines());
        assertEquals("前35\n", trace.result().stdout());
        assertEquals(Cause.ENTRY, trace.first().cause());
        var before = trace.states().get(1);
        assertEquals("前", before.stdout());
        assertEquals(Cause.BREAKPOINT, before.cause());
        var inside = trace.states().get(3);
        assertEquals(2, inside.depth());
        assertEquals("10", inside.frames().getFirst().variables().get("y").text());
        assertEquals(6, inside.frames().getLast().line());
        var after = trace.states().getLast();
        assertEquals(Cause.BREAKPOINT, after.cause());
        var ref = before.frames().getFirst().variables().get("a");
        assertEquals(ref, after.frames().getFirst().variables().get("a"));
        assertEquals("1", before.objects().get(ref.id()).items().getFirst().text());
        assertEquals("10", after.objects().get(ref.id()).items().getFirst().text());
        assertEquals("20", after.objects().get(ref.id()).items().get(1).text());
        assertThrows(UnsupportedOperationException.class, () -> before.objects().clear());
    }

    @Test void scriptBinaryIoNeverConsumesDebuggerCommandsAndModuleMetadataIsValid() {
        String code = """
                from dataclasses import dataclass
                import sys, os
                @dataclass
                class Box:
                    name: str
                box = Box(sys.stdin.buffer.read().decode('utf-8'))
                print(f"{__name__} {__file__} {box.name}")
                os.write(2, b"warn")
                print("done")
                """;
        var trace = run(code, "中文 🌞", Set.of(9), false, (session, pause) -> assertTrue(session.command(CONTINUE)));
        assertTrue(trace.result().ok(), trace.result().details());
        assertEquals(List.of(9), trace.lines());
        assertEquals("__main__ main.py 中文 🌞\n", trace.first().stdout());
        assertEquals("warn", trace.first().stderr());
        assertEquals(trace.first().stdout() + "done\n", trace.result().stdout());
    }

    @Test void structuresAliasesCyclesAndSlotsAreReadWithoutInvokingProperties() {
        String code = """
                from collections import deque, Counter
                class ListNode:
                    __slots__ = ('val', 'next')
                    def __init__(self, value):
                        self.val, self.next = value, None
                    def __repr__(self):
                        raise AssertionError('repr')
                    @property
                    def dangerous(self):
                        raise AssertionError('property')
                class TreeNode:
                    def __init__(self):
                        self.val, self.left, self.right = 7, None, None
                    def __getattribute__(self, name):
                        raise AssertionError('getattr')
                head = ListNode(1)
                head.next = ListNode(2)
                head.next.next = head
                alias = head
                tree = TreeNode()
                grid = [[1, 2], [3, 4]]
                queue = deque([2, 3])
                table = Counter('aba')
                seen = {1, 2, 3}
                text = '汉字✨'
                print('ok')
                """;
        var trace = once(code, (int)code.lines().count());
        assertTrue(trace.result().ok(), trace.result().details());
        var shot = trace.first();
        assertFalse(shot.truncated());
        var frame = shot.frames().getFirst();
        var vars = frame.variables();
        assertEquals(vars.get("alias"), vars.get("head"));
        var objects = shot.objects();
        var first = objects.get(vars.get("head").id());
        assertEquals(Kind.LIST_NODE, first.kind());
        var second = objects.get(first.fields().get("next").id());
        assertEquals(first.id(), second.fields().get("next").id());
        assertEquals(Kind.TREE_NODE, objects.get(vars.get("tree").id()).kind());
        assertEquals(Kind.ARRAY, objects.get(vars.get("grid").id()).kind());
        assertEquals(Kind.QUEUE, objects.get(vars.get("queue").id()).kind());
        assertEquals(Kind.MAP, objects.get(vars.get("table").id()).kind());
        assertEquals(Kind.SET, objects.get(vars.get("seen").id()).kind());
        assertEquals("✨", objects.get(vars.get("text").id()).items().getLast().text());
        var picture = new SnapshotBoard(shot, frame, Set.of(), null, null).draw("", null);
        assertEquals(1, picture.grids().size());
        assertEquals(2, picture.networks().size());
    }

    @Test void largeDataDeepStackAndAliasedListsAreBounded() {
        String code = """
                def recur(n, data):
                    if n:
                        return recur(n-1, data)
                    print(len(data))
                recur(40, list(range(100000)))
                """;
        var trace = once(code, 4);
        assertTrue(trace.result().ok(), trace.result().details());
        var state = trace.first();
        assertEquals(42, state.depth());
        assertEquals(32, state.frames().size());
        assertTrue(state.truncated());
        var data = state.objects().get(state.frames().getFirst().variables().get("data").id());
        assertEquals(100000, data.total());
        assertEquals(96, data.items().size());
        assertEquals("100000\n", trace.result().stdout());
    }

    @Test void exceptionUsesActualFaultLineAndSkipsCaughtErrors() {
        String source = """
                def fail(x):
                    result = 42 // x
                try:
                    int('x')
                except ValueError:
                    print('handled')
                fail(0)
                """;
        var trace = once(source, 999);
        assertEquals(List.of(2), trace.lines());
        assertEquals(Cause.EXCEPTION, trace.first().cause());
        assertTrue(trace.first().reason().contains("ZeroDivisionError"));
        assertEquals("handled\n", trace.first().stdout());
        assertFalse(trace.result().ok());
        assertEquals(2, trace.result().line());
        assertTrue(trace.result().stderr().contains("ZeroDivisionError"));
        assertFalse(trace.result().stderr().contains("studio-runtime.py"));
        var syntax = once("if:\n    pass", 1);
        assertFalse(syntax.result().ok());
        assertTrue(syntax.states().isEmpty());
        assertEquals(1, syntax.result().line());
        var miss = once("print(2)", 999);
        assertTrue(miss.states().isEmpty());
        assertTrue(miss.result().message().contains("没有命中"));
    }

    @Test void repeatedLoopLineAndStepOutHonourUserBreakpoints() {
        var trace = run("for i in range(3):\n    print(i)\n", "", Set.of(2), false, (session, state) ->
                assertTrue(session.command(OUT)));
        assertEquals(List.of(2, 2, 2), trace.lines());
        assertEquals("0\n1\n", trace.states().getLast().stdout());
        assertEquals("0\n1\n2\n", trace.result().stdout());
        var flood = once("print('A' * 100000)", 999);
        assertFalse(flood.result().ok());
        assertTrue(flood.result().message().contains("64 KiB"), flood.result().details());
        assertEquals(JvmRun.MAX_OUTPUT, flood.result().stdout().length());
    }

    @Test void stoppingOrLeavingPausedTooLongReapsTheOwnedInterpreter() throws Exception {
        for (boolean stop : new boolean[]{true, false}) {
            var ready = new CountDownLatch(1);
            try (var session = new PythonSession(ignored -> {}, state -> ready.countDown(),
                    stop ? Duration.ofSeconds(15) : Duration.ofMillis(500))) {
                var result = CompletableFuture.supplyAsync(() -> session.run("while True: pass", "", true));
                assertTrue(ready.await(8, TimeUnit.SECONDS));
                var child = session.childHandle().orElseThrow();
                if (stop) session.cancel();
                var outcome = result.get(6, TimeUnit.SECONDS);
                assertFalse(outcome.ok());
                assertTrue(outcome.message().contains(stop ? "终止" : "超时"), outcome.message());
                assertFalse(child.isAlive());
            }
        }
    }
}
