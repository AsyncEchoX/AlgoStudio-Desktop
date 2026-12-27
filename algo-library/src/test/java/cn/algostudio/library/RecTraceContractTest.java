package cn.algostudio.library;

import cn.algostudio.core.*;
import cn.algostudio.core.Board.*;
import java.util.*;
import java.util.stream.*;
import org.junit.jupiter.api.*;
import static org.junit.jupiter.api.Assertions.*;

/** Catch off-by-one probes, detached dependency arrows and stale call trees, even if the answer is right. */
class RecTraceContractTest {
    private static final String IDS = """
        combine factorial fibonacci subsets permute permute-unique combination-sum
        parentheses phone word-search palindrome-cut n-queens dfs bfs
        islands oranges courses topological union-find dijkstra bellman-ford
        floyd prim kruskal rob rob-memo rob-opt rob-rec
        rob-cycle climb climb-cost max-subarray unique-paths min-path knapsack-01
        knapsack-full partition-equal coin-change coin-count squares word-break lis
        lcs edit longest-palindrome stock-unlimited stock-two stock-k stock-cooldown
        stock-fee triangle max-product valid-parens-length
        """;

    static Stream<String> courses() {
        return Arrays.stream(IDS.strip().split("\\s+"));
    }

    @TestFactory Stream<DynamicTest> sourceAndBoardStayInSync() {
        return courses().map(id ->
            DynamicTest.dynamicTest(id, () -> check(Catalog.get(id))));
    }

    private static void check(Lesson lesson) throws Exception {
        String[] src = lesson.solution().split("\n");
        for (int i = 0; i < src.length; i++) {
            String line = src[i].strip();
            if (!line.isEmpty() && !line.equals("}")) {
                assertFalse(lesson.notes().getOrDefault(i + 1, "").isBlank(), "无逐行讲解 " + line);
            }
        }
        for (Example ex : lesson.examples()) {
            Trace trace = lesson.algorithm().run(ex.input());
            assertEquals(Op.START, trace.at(0).op());
            assertEquals(Op.OUTPUT, trace.last().op());
            assertTrue(src[trace.last().line() - 1].strip().startsWith("return"), ex.input());
            int quizzes = 0;
            for (int i = 0; i < trace.size(); i++) {
                Frame f = trace.at(i);
                String where = lesson.id() + " #" + f.number() + " L" + f.line() + " " + f.op();
                assertFalse(src[f.line() - 1].strip().equals("}"), where);
                assertTrue(lesson.notes().containsKey(f.line()), where);
                assertTrue(f.stats().maxDepth() >= f.stack().size(), where);
                int before = i == 0 ? 0 : trace.at(i-1).stack().size();
                if (f.stack().size() > before) {
                    assertEquals(before + 1, f.stack().size(), where);
                    assertEquals(Op.ENTER_FUNCTION, f.op(), where);
                    Call callee = f.stack().getLast();
                    assertTrue(src[callee.line()-1].contains(callee.name() + "("), where);
                } else if (f.stack().size() < before) {
                    assertEquals(before - 1, f.stack().size(), where);
                    assertEquals(Op.RETURN_FUNCTION, f.op(), where);
                    assertNotNull(f.returned(), where);
                    Call callee = trace.at(i-1).stack().getLast();
                    assertEquals(callee.name(), f.returned().name(), where);
                    assertEquals(callee.args(), f.returned().args(), where);
                    assertEquals(callee.line(), f.returned().line(), where);
                    assertFalse(f.returned().result().isBlank(), where);
                }
                if (f.quiz() != null) {
                    assertTrue(i > 0, where);
                    assertFalse(f.quiz().question().isBlank(), where);
                    assertFalse(f.quiz().reason().isBlank(), where);
                    quizzes++;
                }
                for (Lane row : f.board().lanes()) {
                    int n = row.values().size();
                    assertTrue(row.lo() == -1 && row.hi() == -1 ||
                        0 <= row.lo() && row.lo() <= row.hi() && row.hi() <= n, where);
                    for (int at : row.pointers().values()) assertTrue(at >= -1 && at <= n, where);
                    inside(row.active(), n, where);
                    inside(row.done(), n, where);
                    inside(row.deps(), n, where);
                }
                for (Grid g : f.board().grids()) {
                    int n = g.values().size();
                    assertTrue(g.current() >= -1 && g.current() < n, where);
                    inside(g.deps(), n, where);
                    inside(g.path(), n, where);
                }
                for (Network net : f.board().networks()) {
                    Set<Integer> seen = new HashSet<>();
                    int active = 0, path = 0;
                    for (Vertex v : net.nodes()) {
                        assertTrue(seen.add(v.id()), where);
                        if (v.mark() == Mark.ACTIVE) active++;
                        if (v.mark() == Mark.PATH) path++;
                    }
                    for (Edge e : net.edges()) {
                        assertTrue(seen.contains(e.from()) && seen.contains(e.to()), where);
                    }
                    for (var pointer : net.pointers().entrySet()) {
                        assertTrue(seen.contains(pointer.getValue()), where);
                        assertEquals(pointer.getValue().toString(), f.vars().get(pointer.getKey()),
                            where + " 图中指针 " + pointer.getKey());
                    }
                    if (net.shape() == Shape.RECURSION) {
                        assertEquals(f.stack().isEmpty() ? 0 : 1, active, where);
                        assertEquals(f.stack().size(), path + active, where);
                    }
                }
            }
            if (ex.equals(lesson.examples().getFirst())) {
                assertTrue(quizzes > 0, "默认样例未触发预测");
            }
        }
    }

    private static void inside(List<Integer> indices, int size, String at) {
        for (int i : indices) {
            assertTrue(i >= 0 && i < size, () -> at + " 格子 " + i + " 越界，长度 " + size);
        }
    }
}
