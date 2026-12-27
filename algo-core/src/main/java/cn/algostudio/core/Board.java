package cn.algostudio.core;

import java.util.*;

/** A logical drawing. All indices are zero-based. A cursor may sit outside the row. */
public record Board(List<Lane> lanes, List<Network> networks, List<Grid> grids) {
    public static final Board EMPTY = new Board(List.of(), List.of(), List.of());
    public Board { lanes = List.copyOf(lanes); networks = List.copyOf(networks); grids = List.copyOf(grids); }
    public enum Kind { ARRAY, STRING, STACK, QUEUE, DEQUE, HASH, HEAP, DP, PATH, RESULT, DISTANCE }
    public enum Shape { LIST, TREE, GRAPH, RECURSION, TRIE }
    public enum Mark { NORMAL, ACTIVE, DONE, PATH, FOCUS, MUTED, RED, BLACK }
    /** Range [lo,hi) with lo=-1 for none. active items, dep arrows towards first active, swap indices a,b (-1 none).
     * For the jump game cursors i,curEnd,nextEnd also specify reach intervals. */
    public record Lane(String name, Kind kind, List<String> values, Map<String,Integer> pointers,
                       int lo, int hi, List<Integer> active, List<Integer> done, List<Integer> deps, int a, int b) {
        public Lane {
            values=Blocks.freeze(values); pointers=ordered(pointers); active=List.copyOf(active);
            done=List.copyOf(done); deps=List.copyOf(deps);
        }
        public Lane(String name, Kind kind, List<String> values) {
            this(name, kind, values, Map.of(), -1,-1,List.of(),List.of(),List.of(),-1,-1);
        }
    }
    public record Vertex(int id, String label, Mark mark) {}
    /** Empty label means unweighted. A directed arc has an arrowhead. In TREE order use L,R labels. */
    public record Edge(int from, int to, String label, boolean directed, Mark mark) {}
    public record Network(String name, Shape shape, List<Vertex> nodes, List<Edge> edges, Map<String,Integer> pointers) {
        public Network { nodes=Blocks.freeze(nodes); edges=Blocks.freeze(edges); pointers=ordered(pointers); }
    }
    /** Index in values, deps and path = r * cols + c. current=-1 for no focus. */
    public record Grid(String name, int rows, int cols, List<String> values, int current, List<Integer> deps, List<Integer> path) {
        public Grid { values=Blocks.freeze(values); deps=List.copyOf(deps); path=List.copyOf(path);
            if (rows<0 || cols<0 || (long)rows*cols != values.size()) throw new IllegalArgumentException("表格尺寸不匹配");
        }
    }
    public static <K,V> Map<K,V> ordered(Map<K,V> m) {
        return Collections.unmodifiableMap(new LinkedHashMap<>(m));
    }
}
