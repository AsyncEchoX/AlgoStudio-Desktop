package cn.algostudio.library;

import cn.algostudio.core.*;
import java.util.*;
import java.util.stream.IntStream;
import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.*;

/** Small exhaustive oracles intentionally differ from the presented algorithms. */
class GraphReferenceTest {
    private final Random random = new Random(206_743L);

    private Trace trace(String id, String input) throws Exception {
        Trace result = Catalog.get(id).algorithm().run(input);
        assertTrue(result.last().stack().isEmpty());
        return result;
    }

    private String run(String id, String input) throws Exception { return trace(id, input).result(); }

    private static String matrix(int[][] a) {
        if (a.length == 0) return "[]";
        StringJoiner rows = new StringJoiner(";");
        for (int[] row : a) rows.add(Arrays.toString(row));
        return rows.toString();
    }

    private int[][] edges(int n, int max, boolean weighted) {
        int[][] es = new int[random.nextInt(max+1)][weighted ? 3 : 2];
        for (int[] e : es) {
            e[0] = random.nextInt(n);
            e[1] = random.nextInt(n);
            if (weighted) e[2] = random.nextInt(-6, 10);
        }
        return es;
    }

    /** Transitive closure of an undirected graph, with optional edge selection. */
    private static int components(int n, int[][] edges, int mask) {
        boolean[][] reach = new boolean[n][n];
        for (int i = 0; i < n; i++) reach[i][i] = true;
        for (int i = 0; i < edges.length; i++) {
            if ((mask & (1 << i)) == 0) continue;
            int u = edges[i][0], v = edges[i][1];
            reach[u][v] = reach[v][u] = true;
        }
        for (int k = 0; k < n; k++) for (int u = 0; u < n; u++) for (int v = 0; v < n; v++) {
            reach[u][v] |= reach[u][k] && reach[k][v];
        }
        int groups = 0;
        for (int i = 0; i < n; i++) {
            boolean first = true;
            for (int j = 0; j < i; j++) first &= !reach[i][j];
            if (first) groups++;
        }
        return groups;
    }

    @Test void traversalsUseDeclaredOrderAndReachEveryVertexInTheComponent() throws Exception {
        for (int trial = 0; trial < 60; trial++) {
            int n = random.nextInt(1,10), start = random.nextInt(n);
            int[][] es = edges(n, 17, false);
            String input = n + "\n" + start + "\n" + matrix(es);
            List<List<Integer>> g = new ArrayList<>();
            for (int i = 0; i < n; i++) g.add(new ArrayList<>());
            for (int[] e : es) {
                g.get(e[0]).add(e[1]);
                g.get(e[1]).add(e[0]);
            }
            Set<Integer> dfs = new LinkedHashSet<>();
            Deque<Integer> pending = new ArrayDeque<>();
            pending.push(start);
            while (!pending.isEmpty()) {
                int u = pending.pop();
                if (!dfs.add(u)) continue;
                for (int v : g.get(u).reversed()) pending.push(v);
            }
            Set<Integer> bfs = new LinkedHashSet<>(), layer = new LinkedHashSet<>(Set.of(start));
            while (!layer.isEmpty()) {
                bfs.addAll(layer);
                Set<Integer> next = new LinkedHashSet<>();
                for (int v : layer) next.addAll(g.get(v));
                next.removeAll(bfs);
                layer = next;
            }
            assertEquals(dfs.toString(), run("dfs", input), input);
            assertEquals(bfs.toString(), run("bfs", input), input);
            assertEquals(String.valueOf(components(n, es, -1)), run("union-find", n + "\n" + matrix(es)), input);
        }
    }

    private static boolean valid(int[] order, int[][] prerequisites) {
        int[] rank = new int[order.length];
        for (int i = 0; i < order.length; i++) rank[order[i]] = i;
        for (int[] p : prerequisites) if (rank[p[1]] >= rank[p[0]]) return false;
        return true;
    }

    private static boolean hasOrder(int[] order, int at, int[][] prerequisites) {
        if (at == order.length) return valid(order, prerequisites);
        for (int k = at; k < order.length; k++) {
            int tmp = order[at]; order[at] = order[k]; order[k] = tmp;
            if (hasOrder(order, at+1, prerequisites)) return true;
            tmp = order[at]; order[at] = order[k]; order[k] = tmp;
        }
        return false;
    }

    @Test void courseCycleAndTopologicalOrderMatchPermutationOracle() throws Exception {
        for (int i = 0; i < 90; i++) {
            int n = random.nextInt(1,7);
            int[][] prerequisites = edges(n, 10, false);
            String input = n + "\n" + matrix(prerequisites);
            boolean exists = hasOrder(IntStream.range(0, n).toArray(), 0, prerequisites);
            assertEquals(Boolean.toString(exists), run("courses", input), input);
            String order = run("topological", input);
            if (!exists) assertEquals("[]", order);
            else {
                int[] a = Arrays.stream(order.substring(1, order.length()-1).split(", ")).mapToInt(Integer::parseInt).toArray();
                assertArrayEquals(IntStream.range(0, n).toArray(), Arrays.stream(a).sorted().toArray());
                assertTrue(valid(a, prerequisites), input);
            }
        }
    }

    /** Flood labels propagate to a fixed point by simultaneous grid scans. */
    private static int islands(int[][] grid) {
        int rows = grid.length, cols = grid[0].length;
        int[] label = new int[rows*cols];
        for (int i = 0; i < label.length; i++) if (grid[i/cols][i%cols] == 1) label[i] = i + 1;
        boolean changed = true;
        while (changed) {
            changed = false;
            int[] next = label.clone();
            for (int i = 0; i < label.length; i++) {
                if (label[i] == 0) continue;
                for (int j = 0; j < label.length; j++) {
                    if (label[j] != 0 && Math.abs(i/cols - j/cols) + Math.abs(i%cols-j%cols) == 1) {
                        next[i] = Math.min(next[i], label[j]);
                    }
                }
                changed |= next[i] != label[i];
            }
            label = next;
        }
        return (int)Arrays.stream(label).filter(x -> x != 0).distinct().count();
    }

    private static int simultaneousRot(int[][] grid) {
        int cols = grid[0].length;
        int minutes = 0;
        for (;;) {
            List<Integer> infection = new ArrayList<>();
            boolean fresh = false;
            for (int r = 0; r < grid.length; r++) for (int c = 0; c < cols; c++) {
                if (grid[r][c] != 1) continue;
                fresh = true;
                if ((r > 0 && grid[r-1][c] == 2) || (c > 0 && grid[r][c-1] == 2) ||
                    (r+1 < grid.length && grid[r+1][c] == 2) || (c+1 < cols && grid[r][c+1] == 2)) {
                    infection.add(r*cols + c);
                }
            }
            if (!fresh) return minutes;
            if (infection.isEmpty()) return -1;
            for (int p : infection) grid[p / cols][p % cols] = 2;
            minutes++;
        }
    }

    @Test void gridAlgorithmsAgreeWithSimultaneousScans() throws Exception {
        for (int trial = 0; trial < 70; trial++) {
            int rows = random.nextInt(1, 7), cols = random.nextInt(1, 7);
            StringJoiner input = new StringJoiner(" ");
            int[][] bits = new int[rows][cols], fruit = new int[rows][cols];
            for (int r = 0; r < rows; r++) {
                StringBuilder row = new StringBuilder();
                for (int c = 0; c < cols; c++) {
                    bits[r][c] = random.nextInt(2);
                    fruit[r][c] = random.nextInt(3);
                    row.append(bits[r][c]);
                }
                input.add(row.toString());
            }
            assertEquals(Integer.toString(islands(bits)), run("islands", input.toString()));
            String oranges = matrix(fruit);
            assertEquals(Integer.toString(simultaneousRot(fruit)), run("oranges", oranges), oranges);
        }
    }

    /** Min-plus recurrence by path length reads exclusively from the previous layer. */
    private static String[] boundedDistances(int n, int source, int[][] es) {
        long[] costs = new long[n];
        long inf = Long.MAX_VALUE;
        Arrays.fill(costs, inf);
        costs[source] = 0;
        for (int hops = 1; hops <= n; hops++) {
            long[] next = costs.clone();
            for (int[] e : es) {
                if (costs[e[0]] == inf) continue;
                next[e[1]] = Math.min(next[e[1]], costs[e[0]] + e[2]);
            }
            if (hops == n && !Arrays.equals(costs,next)) return null;
            costs = next;
        }
        return Arrays.stream(costs).mapToObj(v -> v == inf ? "∞" : Long.toString(v)).toArray(String[]::new);
    }

    @Test void shortestPathsIncludingNegativeEdgesAndCycles() throws Exception {
        for (int trial = 0; trial < 65; trial++) {
            int n = random.nextInt(1,7), start = random.nextInt(n);
            int[][] es = edges(n,14,true);
            String[][] all = new String[n][];
            for (int s = 0; s < n; s++) all[s] = boundedDistances(n, s, es);
            String bf = all[start] == null ? "可达负环" : Arrays.toString(all[start]);
            String fw = Arrays.stream(all).anyMatch(Objects::isNull) ? "存在负环" : Arrays.deepToString(all);
            String data = matrix(es);
            assertEquals(bf, run("bellman-ford", n+"\n"+start+"\n"+data), data);
            assertEquals(fw, run("floyd", n+"\n"+data), data);
        }
    }

    @Test void spanningTreeAlgorithmsMatchAllEdgeSubsets() throws Exception {
        for (int trial = 0; trial < 80; trial++) {
            int n = random.nextInt(1,7);
            int[][] es = edges(n, 10, true);
            long best = Long.MAX_VALUE;
            for (int mask = 0; mask < (1 << es.length); mask++) {
                if (Integer.bitCount(mask) != n-1 || components(n,es,mask) != 1) continue;
                long cost = 0;
                for (int i = 0; i < es.length; i++) if ((mask & (1 << i)) != 0) cost += es[i][2];
                best = Math.min(best, cost);
            }
            String input = n + "\n" + matrix(es);
            String expected = best == Long.MAX_VALUE ? "图不连通" : Long.toString(best);
            for (String id : List.of("prim", "kruskal")) {
                Trace h = trace(id, input);
                assertEquals(expected, h.result(), input);
                if (best != Long.MAX_VALUE) {
                    List<Board.Edge> chosen = h.last().board().networks().getFirst().edges().stream()
                        .filter(e -> e.mark() == Board.Mark.PATH).toList();
                    assertEquals(n-1, chosen.size(), input);
                    assertEquals(best, chosen.stream().mapToLong(e -> Long.parseLong(e.label())).sum(), input);
                }
            }
        }
    }

    @Test void rejectMalformedGraphsAndBoards() {
        assertThrows(IllegalArgumentException.class, () -> run("oranges", "0 3"));
        assertThrows(IllegalArgumentException.class, () -> run("islands", "02"));
        assertThrows(IllegalArgumentException.class, () -> run("courses", "2\n1 2"));
        assertThrows(IllegalArgumentException.class, () -> run("prim", "3\n0 1"));
        assertThrows(IllegalArgumentException.class, () -> run("floyd", "3\n-1 0 1"));
        assertThrows(IllegalArgumentException.class, () -> run("bfs", "3\n3\n[]"));
    }
}
