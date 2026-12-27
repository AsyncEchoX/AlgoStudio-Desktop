package cn.algostudio.renderer;

import cn.algostudio.core.Board.*;
import java.util.*;

/** Assign a separate channel to each return, random, parallel or self edge. */
final class EdgeRoutes {
    private record Pair(int a, int b) {}
    private record End(Edge edge, boolean start, int far) {}
    private record Span(Edge edge, int left, int right) {}

    private final Map<Edge,Integer> level = new IdentityHashMap<>();
    private final Map<Edge,Double> start = new IdentityHashMap<>(), end = new IdentityHashMap<>();
    private final Map<Edge,Double> curve = new IdentityHashMap<>();
    int rows;

    EdgeRoutes(Network net) {
        switch (net.shape()) {
            case LIST -> list(net);
            case GRAPH -> graph(net);
            default -> { }
        }
    }

    int row(Edge e) { return level.getOrDefault(e, -1); }
    double from(Edge e) { return start.getOrDefault(e, -.27); }
    double to(Edge e) { return end.getOrDefault(e, .27); }
    double bend(Edge e) { return curve.getOrDefault(e, 0d); }

    private void list(Network net) {
        Map<Integer,Integer> order = new HashMap<>();
        for (int i = 0; i < net.nodes().size(); i++) order.put(net.nodes().get(i).id(), i);
        Map<Integer,List<End>> ports = new HashMap<>();
        Set<Pair> successors = new HashSet<>();
        for (Edge e : net.edges()) if (e.label().equals("next")) successors.add(new Pair(e.from(), e.to()));
        List<Span> spans = new ArrayList<>();
        for (Edge e : net.edges()) {
            Integer a = order.get(e.from()), b = order.get(e.to());
            // During reversal prev and next can momentarily point from the same node to the same neighbour.
            boolean same = e.label().equals("prev") && successors.contains(new Pair(e.from(), e.to()));
            if (a == null || b == null || Math.abs(a - b) == 1 && !same && !e.label().equals("random")) continue;
            spans.add(new Span(e, Math.min(a, b), Math.max(a, b)));
            ports.computeIfAbsent(a, x -> new ArrayList<>()).add(new End(e, true, b));
            ports.computeIfAbsent(b, x -> new ArrayList<>()).add(new End(e, false, a));
        }
        // At a shared endpoint incoming arrowheads must not sit on outgoing stems.
        for (List<End> ends : ports.values()) {
            ends.sort(Comparator.comparingInt(End::far));
            for (int i = 0; i < ends.size(); i++) {
                End e = ends.get(i);
                double offset = ends.size() == 1 ? 0 : .54 * i / (ends.size() - 1) - .27;
                (e.start ? start : end).put(e.edge, offset);
            }
        }
        spans.sort(Comparator.comparingInt(s -> s.right - s.left));
        List<NavigableMap<Integer,Integer>> tracks = new ArrayList<>();
        for (Span span : spans) {
            int i = 0;
            for (; i < tracks.size(); i++) {
                var prev = tracks.get(i).floorEntry(span.right);
                if (prev == null || prev.getValue() < span.left) break;
            }
            if (i == tracks.size()) tracks.add(new TreeMap<>());
            tracks.get(i).put(span.left, span.right);
            level.put(span.edge, i);
        }
        rows = tracks.size();
    }

    private void graph(Network net) {
        Map<Pair,List<Edge>> groups = new HashMap<>();
        for (Edge e : net.edges()) {
            var key = new Pair(Math.min(e.from(), e.to()), Math.max(e.from(), e.to()));
            groups.computeIfAbsent(key, k -> new ArrayList<>()).add(e);
        }
        for (var entry : groups.entrySet()) {
            var edges = entry.getValue();
            var key = entry.getKey();
            if (key.a == key.b) {
                rows = Math.max(rows, edges.size());
                for (int i = 0; i < edges.size(); i++) level.put(edges.get(i), i);
            } else if (edges.size() > 1) {
                for (int i = 0; i < edges.size(); i++) {
                    Edge e = edges.get(i);
                    double bend = (i - (edges.size() - 1) / 2.0) * 28;
                    curve.put(e, e.from() == key.a ? bend : -bend);
                }
            }
        }
    }
}
