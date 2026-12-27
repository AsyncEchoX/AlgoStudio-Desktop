package cn.algostudio.renderer;

import cn.algostudio.core.Board.*;
import java.util.*;
import static java.lang.Math.*;

/** Two alternative views of the same immutable edge set. */
final class Adjacency extends Block {
    private record Entry(String text, double x, double width, Mark mark) {}
    private final Network net;
    private final Map<Integer,List<Entry>> entries = new HashMap<>();
    private final Set<Integer> changed = new HashSet<>();
    private final double indexWidth;
    private final boolean fallback;

    static Block of(String key, Network net, double w, int mode) {
        int n = net.nodes().size();
        if (mode == 1 || n > 128) return new Adjacency(key, net, w, mode == 2);
        Map<Integer,Integer> ids = new HashMap<>();
        List<String> labels = new ArrayList<>();
        for (var node : net.nodes()) { ids.put(node.id(), labels.size()); labels.add(node.label()); }
        var values = new ArrayList<>(Collections.nCopies(n * n, "·"));
        List<Integer> route = new ArrayList<>();
        int current = -1;
        for (var e : net.edges()) {
            Integer a = ids.get(e.from()), b = ids.get(e.to());
            if (a == null || b == null) continue;
            String text = e.label().isBlank() ? "1" : e.label();
            append(values, a * n + b, text);
            if (!e.directed() && !a.equals(b)) append(values, b * n + a, text);
            if (e.mark() == Mark.ACTIVE || e.mark() == Mark.FOCUS) current = a * n + b;
            if (e.mark() == Mark.PATH || e.mark() == Mark.DONE) {
                route.add(a * n + b);
                if (!e.directed()) route.add(b * n + a);
            }
        }
        return new GridBlock(key, new Grid("邻接矩阵  ·  行为起点", n, n, values, current, List.of(), route), w, true, labels);
    }

    /** Parallel edges keep their original weights, including zero. The dot denotes absence. */
    private static void append(List<String> cells, int index, String label) {
        String old = cells.get(index);
        cells.set(index, old.equals("·") ? label : old + "/" + label);
    }

    private Adjacency(String key, Network net, double w, boolean fallback) {
        super(key, w); this.net = net; this.fallback = fallback;
        var labels = new HashMap<Integer,String>();
        double largest = 49;
        for (var v : net.nodes()) {
            labels.put(v.id(), v.label());
            largest = max(largest, Ink.tokenWidth(v.label()) + 12);
        }
        indexWidth = largest;
        for (var e : net.edges()) {
            String weight = e.label().isBlank() ? "" : "(" + e.label() + ")";
            add(e.from(), labels.getOrDefault(e.to(), "?") + weight, e.mark());
            if (!e.directed() && e.from() != e.to()) add(e.to(), labels.getOrDefault(e.from(), "?") + weight, e.mark());
        }
        for (int i = 0; i < net.nodes().size(); i++) {
            var v = net.nodes().get(i);
            if (!entries.containsKey(v.id())) add(v.id(), "∅", Mark.MUTED);
            if (v.mark() == Mark.ACTIVE) focus(indexWidth / 2, 44 + i * 32, 7);
            if (changed.contains(v.id())) for (var e : entries.get(v.id()))
                if (e.mark == Mark.ACTIVE || e.mark == Mark.FOCUS) focus(e.x + e.width / 2, 44 + i * 32, 9);
        }
        height = 31 + max(1, net.nodes().size()) * 32;
    }

    private void add(int id, String label, Mark mark) {
        if (mark == Mark.ACTIVE || mark == Mark.FOCUS) changed.add(id);
        List<Entry> row = entries.computeIfAbsent(id, k -> new ArrayList<>());
        double x = row.isEmpty() ? indexWidth + 36 : row.getLast().x + row.getLast().width + 14;
        double w = Ink.valueWidth(label, 14, false, 210) + 4;
        row.add(new Entry(label, x, w, mark));
        width = max(width, x + w + 8);
    }

    @Override void paint(Ink p, Block old, double part) {
        p.caption("邻接表", fallback ? "超过 128 点，按邻居展开" : "顶点  →  邻居（边权）", width, p.muted);
        if (net.nodes().isEmpty()) p.center("空", width / 2, 44, 13, false, p.muted, width);
        double x = max(1, p.left + 6);
        for (int i = 0; i < net.nodes().size(); i++) {
            var v = net.nodes().get(i);
            double y = 44 + i * 32;
            if (!p.visible(0, y - 15, width, 30)) continue;
            var c = changed.contains(v.id()) ? p.amber : p.mark(v.mark());
            for (Entry e : entries.get(v.id())) if (p.visible(e.x, y - 13, e.width, 26)) {
                var color = e.mark == Mark.NORMAL ? p.text : p.mark(e.mark);
                p.value(e.text, e.x + e.width / 2, y, 14, false, color, e.width);
            }
            if (x > 1) p.box(x - 6, y - 15, indexWidth + 36, 30, 0, p.bg, null, 0);
            p.box(x, y - 13, indexWidth, 26, 4, p.surface, c, 1.2);
            p.value(v.label(), x + indexWidth / 2, y, 14, true, p.text, indexWidth - 5);
            p.arrow(x + indexWidth + 5, y, x + indexWidth + 25, y, c, 1.5, 5);
        }
    }

    @Override Hit hit(double x, double y) {
        int i = (int)round((y - 44) / 32);
        if (i < 0 || i >= net.nodes().size()) return null;
        Vertex v = net.nodes().get(i);
        var labels = new StringJoiner("   ");
        for (var e : entries.get(v.id())) labels.add(e.text);
        return new Hit(v.label() + " → " + labels);
    }
}
