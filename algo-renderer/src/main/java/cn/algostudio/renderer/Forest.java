package cn.algostudio.renderer;

import cn.algostudio.core.Board.*;
import java.util.*;

/** Spanning forest with explicit stacks so malformed cyclic inputs cannot overflow the FX thread. */
final class Forest {
    final Map<Integer,List<Integer>> children = new HashMap<>();
    final Set<Integer> parents = new HashSet<>();
    final Map<Integer,Integer> depths = new HashMap<>();
    final Map<Integer,Double> centers = new HashMap<>();
    int levels;
    double columns;

    static boolean isThread(Network net, Edge e) {
        return net.shape() == Shape.TREE && e.directed() && e.label().equals("回");
    }

    Forest(Network net, String key, Block.Settings settings) {
        List<Edge> edges = new ArrayList<>(net.edges());
        edges.sort(Comparator.comparingInt(e -> e.label().equals("L") ? -1 : e.label().equals("R") ? 1 : 0));
        Set<Integer> destination = new HashSet<>();
        Set<Integer> ids = new LinkedHashSet<>();
        Map<Integer,String> side = new HashMap<>();
        for (Vertex node : net.nodes()) ids.add(node.id());
        for (Edge edge : edges) {
            // An inorder thread leads back to an ancestor. It never changes the tree layout.
            if (isThread(net,edge) || (net.shape()==Shape.TREE && edge.label().equals("next"))) continue;
            if (!ids.contains(edge.from()) || !ids.contains(edge.to()) || edge.from() == edge.to()) continue;
            children.computeIfAbsent(edge.from(), k -> new ArrayList<>()).add(edge.to());
            parents.add(edge.from()); destination.add(edge.to());
            side.put(edge.to(), edge.label());
        }

        List<Integer> roots = new ArrayList<>(), order = new ArrayList<>();
        Set<Integer> visited = new HashSet<>();
        Deque<Integer> pending = new ArrayDeque<>();
        var starts = new ArrayList<Integer>();
        for (int id : ids) if (!destination.contains(id)) starts.add(id);
        starts.addAll(ids);
        for (int id : starts) {
            if (!visited.add(id)) continue;
            roots.add(id); pending.addLast(id); depths.put(id, 0);
            while (!pending.isEmpty()) {
                int parent = pending.removeFirst();
                int depth = depths.get(parent);
                boolean folded = settings.folded.contains(new Block.NodeKey(key, parent));
                if (depth >= 0) {
                    order.add(parent); levels = Math.max(levels, depth + 1);
                }
                List<Integer> actual = new ArrayList<>();
                for (int child : children.getOrDefault(parent, List.of())) if (visited.add(child)) {
                    if (!folded && depth >= 0) actual.add(child);
                    depths.put(child, folded || depth < 0 ? -1 : depth + 1);
                    pending.addLast(child);
                }
                children.put(parent, actual);
            }
        }

        Map<Integer,Double> sizes = new HashMap<>(), start = new HashMap<>();
        for (int i = order.size() - 1; i >= 0; --i) {
            int id = order.get(i);
            double size = 0;
            for (int child : children.get(id)) size += sizes.get(child);
            sizes.put(id, Math.max(1, size));
        }
        for (int root : roots) {
            start.put(root, columns); columns += sizes.get(root);
        }
        for (int id : order) {
            double pos = start.get(id), x = pos + sizes.get(id) / 2;
            var kids = children.get(id);
            if (kids.size() == 1 && net.shape() == Shape.TREE) {
                String s = side.getOrDefault(kids.getFirst(), "");
                x += s.equals("L") ? .2 : s.equals("R") ? -.2 : 0;
            }
            centers.put(id, x);
            for (int child : kids) { start.put(child, pos); pos += sizes.get(child); }
        }
    }
}
