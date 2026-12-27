package cn.algostudio.library;

import cn.algostudio.core.*;
import cn.algostudio.core.Board.*;
import java.util.*;
import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.*;

class RecLandmarksTest {
    private static Trace run(String id, String input) throws Exception {
        return Catalog.get(id).algorithm().run(input);
    }

    @Test void combinationsMatchEverySubsetMaskAndLexicographicOrder() throws Exception {
        for (int n = 0; n <= 8; n++) {
            for (int k = 0; k <= n; k++) {
                List<String> expected = new ArrayList<>();
                for (int mask = 0; mask < (1 << n); mask++) {
                    if (Integer.bitCount(mask) != k) continue;
                    List<Integer> answer = new ArrayList<>();
                    for (int j = 0; j < n; j++) {
                        if ((mask & (1 << j)) != 0) answer.add(j + 1);
                    }
                    expected.add(answer.toString());
                }
                Collections.sort(expected); // all candidate numbers have exactly one digit
                Trace history = run("combine", n + "\n" + k);
                assertEquals(expected.toString(), history.result());
                assertEquals(k + 1, history.last().stats().maxDepth());
                assertTrue(history.last().stack().isEmpty());
                assertTrue(history.last().board().lanes().getFirst().values().isEmpty());
            }
        }
    }

    @Test void combinationBranchesAreBalancedAndCopied() throws Exception {
        Trace h = run("combine", "4\n2");
        Set<Op> actions = EnumSet.noneOf(Op.class);
        int depth = 0, chosen = 0, answers = 0;
        List<String> snapshots = new ArrayList<>();
        for (int i = 0; i < h.size(); i++) {
            Frame f = h.at(i);
            actions.add(f.op());
            if (f.op() == Op.ENTER_FUNCTION) depth++;
            if (f.op() == Op.RETURN_FUNCTION && depth > 0) depth--;
            if (f.op() == Op.PUSH) chosen++;
            if (f.op() == Op.BACKTRACK) chosen--;
            List<String> path = f.board().lanes().getFirst().values();
            List<String> copies = f.board().lanes().getLast().values();
            if (f.op() == Op.ENTER_FUNCTION) {
                Network tree = f.board().networks().getFirst();
                assertEquals(Shape.RECURSION, tree.shape());
                Vertex current = tree.nodes().stream().filter(v -> v.mark() == Mark.ACTIVE).findFirst().orElseThrow();
                assertEquals(path.toString(), current.label());
            }
            if (f.op() == Op.BACKTRACK) {
                Frame child = h.at(i - 1);
                assertEquals(Op.RETURN_FUNCTION, child.op());
                List<String> old = child.board().lanes().getFirst().values();
                assertEquals(old.subList(0, old.size()-1), path);
                assertEquals(old.getLast(), f.vars().get("x"));
            }
            if (f.op() == Op.PRUNE) {
                assertEquals("4", f.vars().get("x"));
                assertEquals("2", f.vars().get("need"));
                assertTrue(path.isEmpty());
            }
            if (f.op() == Op.WRITE) {
                answers++;
                snapshots.add(path.toString());
            }
            assertEquals(chosen, path.size());
            assertEquals(depth, f.stack().size());
            assertEquals(snapshots, copies);
            assertEquals(path.toString(), f.vars().get("path"), "path #" + f.number());
            assertEquals(copies.toString(), f.vars().get("ans"), "ans #" + f.number());
        }
        assertEquals(6, answers);
        assertEquals(0, chosen);
        assertEquals(0, depth);
        assertTrue(actions.containsAll(Set.of(Op.PUSH, Op.BACKTRACK, Op.PRUNE, Op.ENTER_FUNCTION,
                Op.RETURN_FUNCTION, Op.WRITE, Op.OUTPUT)));
    }

    @Test void robberImplementationsAgreeWithExhaustiveIndependentSets() throws Exception {
        Random rd = new Random(198_2026L);
        for (int trial = 0; trial < 55; trial++) {
            int[] a = rd.ints(rd.nextInt(10), 0, 11).toArray();
            int expected = 0;
            for (int mask = 0; mask < (1 << a.length); mask++) {
                if ((mask & (mask << 1)) != 0) continue;
                int revenue = 0;
                for (int i = 0; i < a.length; i++) if ((mask & (1 << i)) != 0) revenue += a[i];
                expected = Math.max(expected, revenue);
            }
            for (String id : List.of("rob", "rob-opt", "rob-memo", "rob-rec")) {
                Trace trace = run(id, Arrays.toString(a));
                assertEquals(Integer.toString(expected), trace.result(), id + " " + Arrays.toString(a));
                assertTrue(trace.last().stack().isEmpty());
                if (id.equals("rob")) {
                    List<Integer> picked = trace.last().board().lanes().getFirst().done();
                    assertEquals(picked.toString(), trace.last().vars().get("picked"));
                    int last = -2, sum = 0;
                    for (int j : picked) {
                        assertTrue(j > last + 1, "恢复的下标应递增且互不相邻");
                        sum += a[j];
                        last = j;
                    }
                    assertEquals(expected, sum, "所选房屋总金额必须等于最优金额");
                }
            }
        }
    }

    @Test void robberDependenciesAndReuseAreRecorded() throws Exception {
        String input = "2 7 9 3 1";
        Trace trace = run("rob", input);
        assertEquals("12", trace.result());
        List<String> expected = List.of("0","2","7","11","11","12");
        assertEquals(expected, trace.last().board().lanes().getLast().values());
        assertEquals(List.of(0, 2, 4), trace.last().board().lanes().getFirst().done());
        int[] take = {0, 2, 7, 11, 10, 12};
        int updates = 0;
        for (int i = 0; i < trace.size(); i++) {
            Frame f = trace.at(i);
            if (f.op() != Op.UPDATE_DP) continue;
            int j = updates++;
            Lane dp = f.board().lanes().getLast();
            assertEquals(List.of(j), dp.active());
            assertEquals(expected.get(j), dp.values().get(j));
            assertEquals(j == 0 ? List.of() : j == 1 ? List.of(0) : List.of(j - 2, j - 1), dp.deps());
            if (j == 0) continue;
            assertEquals(Integer.toString(take[j]), f.vars().get("take"));
            assertEquals(expected.get(j-1), f.vars().get("skip"));
            if (j == 1) continue;
            assertEquals(Integer.toString(j), f.vars().get("i"));
            assertNotNull(f.quiz());
            assertEquals(expected.get(j), f.quiz().answer());
        }
        assertEquals(expected.size(), updates);
        assertTrue(run("rob-rec", input).last().stats().calls() > run("rob-memo", input).last().stats().calls());
    }

    @Test void dijkstraMatchesFloydWarshallOnRandomMultigraphs() throws Exception {
        Random rd = new Random(743_2026L);
        final long inf = Long.MAX_VALUE / 4;
        for (int trial = 0; trial < 110; trial++) {
            int n = rd.nextInt(1, 9), source = rd.nextInt(n);
            long[][] d = new long[n][n];
            for (int i = 0; i < n; i++) {
                Arrays.fill(d[i], inf);
                d[i][i] = 0;
            }
            StringJoiner edges = new StringJoiner(";");
            for (int e = rd.nextInt(22); e > 0; e--) {
                int u = rd.nextInt(n), v = rd.nextInt(n);
                int w = rd.nextInt(10) == 0 ? Integer.MAX_VALUE : rd.nextInt(12);
                d[u][v] = Math.min(d[u][v], w);
                edges.add(u + " " + v + " " + w);
            }
            for (int k = 0; k < n; k++) for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) {
                d[i][j] = Math.min(d[i][j], d[i][k] + d[k][j]);
            }
            long[] expected = Arrays.stream(d[source]).map(v -> v == inf ? -1 : v).toArray();
            String input = n + "\n" + source + "\n" + (edges.length() == 0 ? "[]" : edges);
            Trace trace = run("dijkstra", input);
            assertEquals(Arrays.toString(expected), trace.result(), input);
            assertEquals(trace.result(), trace.last().board().lanes().getFirst().values().toString());
            verifyRoutes(source, trace);
            List<String> order = trace.last().board().lanes().getLast().values();
            assertEquals(order.size(), new HashSet<>(order).size());
            assertEquals(Arrays.stream(expected).filter(v -> v >= 0).count(), order.size());
            long last = 0;
            for (String vertex : order) {
                long next = expected[Integer.parseInt(vertex)];
                assertTrue(next >= last);
                last = next;
            }
            Set<Integer> reached = new HashSet<>();
            reached.add(source);
            for (Edge e : trace.last().board().networks().getFirst().edges()) {
                if (e.mark() != Mark.PATH) continue;
                assertTrue(reached.add(e.to()), "每个可达的非源点只能有一条前驱边");
                assertTrue(expected[e.from()] >= 0);
                assertEquals(expected[e.to()], expected[e.from()] + Integer.parseInt(e.label()));
            }
            assertEquals(order.size(), reached.size());
        }
    }

    private static void verifyRoutes(int source, Trace trace) {
        for (int i = 0; i < trace.size(); i++) {
            Frame f = trace.at(i);
            boolean update = f.op() == Op.UPDATE_EDGE;
            if (!update && f.op() != Op.VISIT_NODE) continue;
            int target = Integer.parseInt(f.vars().get(update ? "v" : "u"));
            Network graph = f.board().networks().getFirst();
            Lane dist = f.board().lanes().getFirst();
            Deque<String> route = new ArrayDeque<>();
            Set<Integer> seen = new HashSet<>();
            int v = target;
            long length = 0;
            while (v != source) {
                assertTrue(seen.add(v), "前驱链不可有环");
                route.addFirst(Integer.toString(v));
                int current = v;
                Edge e = graph.edges().stream()
                    .filter(a -> a.to() == current && a.mark() == Mark.PATH).findFirst().orElseThrow();
                length += Long.parseLong(e.label());
                v = e.from();
            }
            route.addFirst(Integer.toString(source));
            assertEquals(String.join(" → ", route), f.vars().get(update ? "当前路线" : "最短路线"));
            assertEquals(Long.toString(length), dist.values().get(target));
            if (!update) continue;
            assertEquals(target, graph.pointers().get("v"));
            assertEquals(List.of(target), dist.active());
            assertEquals(List.of(graph.pointers().get("u")), dist.deps());
            assertEquals(Op.ENQUEUE, trace.at(i+1).op());
            assertEquals(graph.pointers(), trace.at(i+1).board().networks().getFirst().pointers());
        }
    }

    @Test void dijkstraSkipsStaleEntriesAndPollsInPriorityOrder() throws Exception {
        // Two equal parallel edges must produce one predecessor and one fresh queue entry.
        Trace trace = run("dijkstra", "4\n0\n0 1 5;0 2 1;2 1 1;2 1 1;1 3 0;3 1 0");
        assertEquals("[0, 2, 1, 2]", trace.result());
        List<String> polls = new ArrayList<>();
        int pruned = 0;
        for (int i = 0; i < trace.size(); i++) {
            Frame frame = trace.at(i);
            if (frame.op() == Op.DEQUEUE) {
                String head = "(" + frame.vars().get("p.d()") + "," + frame.vars().get("p.id()") + ")";
                String before = trace.at(i - 1).vars().get("pq · 出队顺序");
                assertTrue(before.startsWith("[" + head));
                polls.add(head);
            }
            if (frame.op() == Op.PRUNE) pruned++;
        }
        assertEquals(List.of("(0,0)", "(1,2)", "(2,1)", "(2,3)", "(5,1)"), polls);
        assertEquals(1, pruned);
    }

    @Test void rejectBadDomainsBeforeRunning() {
        assertThrows(IllegalArgumentException.class, () -> run("combine", "3\n5"));
        assertThrows(IllegalArgumentException.class, () -> run("rob", "1 -1 4"));
        assertThrows(IllegalArgumentException.class, () -> run("dijkstra", "2\n0\n1 0 -1"));
        assertThrows(IllegalArgumentException.class, () -> run("dijkstra", "2\n0\n0 2 3"));
        assertThrows(IllegalArgumentException.class, () -> run("dijkstra", "0\n0\n[]"));
    }
}
