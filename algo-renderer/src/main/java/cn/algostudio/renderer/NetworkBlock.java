package cn.algostudio.renderer;

import cn.algostudio.core.Board.*;
import javafx.geometry.Point2D;
import javafx.scene.paint.Color;

import java.util.*;

import static java.lang.Math.*;

/** Topology layouts share focus, node identities, pointer and edge transitions. */
final class NetworkBlock extends Block {
    private record Node(Vertex v, double x, double y, double w, double h) {
        Node at(double xx, double yy) { return new Node(v, xx, yy, w, h); }
    }
    private record Pair(int a, int b) {}
    private record Port(int from, String name) {}
    private record LinkKey(int from, int to, String name, boolean directed, Wire.Mode route) {}
    private record Link(Edge edge, Wire wire, String label, double labelX, double labelY, double width) {
        LinkKey key() { return new LinkKey(edge.from(), edge.to(), edge.label(), edge.directed(), wire.mode()); }
        boolean plain() { return edge.mark() == Mark.NORMAL || edge.mark() == Mark.MUTED; }
    }
    private final List<Link> links;
    private final Set<LinkKey> paths = new HashSet<>();
    private record Marker(double x, double y, double label) {}
    private static final class Pose {
        final Map<Integer,Node> geometry = new LinkedHashMap<>(), values = new HashMap<>();
        final Map<Integer,Double> opacity = new HashMap<>();
        final Map<String,Marker> markers = new HashMap<>();
        List<Link> links;
        final Map<LinkKey,Double> linkAlpha = new HashMap<>();
    }
    private Pose pose;
    private Map<Integer,Node> drawnNodes() { return pose == null ? nodes : pose.geometry; }
    private Map<Integer,Node> drawnValues() { return pose == null ? nodes : pose.values; }
    private List<Link> drawnLinks() { return pose == null ? links : pose.links; }
    private double alpha(LinkKey key) {
        if (!paths.contains(key)) return 0;
        return pose == null ? 1 : pose.linkAlpha.getOrDefault(key, 1d);
    }
    private double drawnAlpha(int id) {
        if (!nodes.containsKey(id)) return 0;
        return pose == null ? 1 : pose.opacity.getOrDefault(id, 1d);
    }
    private final Network net;
    private final Map<Integer,Node> nodes = new LinkedHashMap<>();
    private final Map<Integer,List<String>> pointers = new HashMap<>();
    private final Set<Pair> arcs = new HashSet<>();
    private final EdgeRoutes routes;
    private final Map<Integer,Point2D> positions = new HashMap<>();
    private final Set<Integer> parents = new HashSet<>(), folded = new HashSet<>();
    private final boolean list, graph, heap;
    private final Lane heapRow;
    private final Set<Integer> outgoing = new HashSet<>(), multipleChildren = new HashSet<>();

    static Block build(String key, Network net, Settings config, double w, double spare) {
        if (net.shape() == Shape.GRAPH && config.graphView > 0)
            return Adjacency.of(key, net, w, config.graphView);
        return new NetworkBlock(key, net, config, w, spare, null);
    }

    static NetworkBlock heap(String key, Lane lane, double w, Settings settings) {
        List<Vertex> nodes = new ArrayList<>();
        List<Edge> edges = new ArrayList<>();
        Set<Integer> done = new HashSet<>(lane.done()), active = new HashSet<>(lane.active());
        for (int i = 0; i < lane.values().size(); i++) {
            Mark mark = active.contains(i) ? Mark.ACTIVE : done.contains(i) ? Mark.DONE : Mark.NORMAL;
            nodes.add(new Vertex(i, lane.values().get(i), mark));
            if (i > 0) edges.add(new Edge((i - 1) / 2, i, i % 2 == 0 ? "R" : "L", false, mark));
        }
        return new NetworkBlock(key, new Network("完全二叉树", Shape.TREE, nodes, edges, Map.of()), settings, w, 160, lane);
    }

    private NetworkBlock(String key, Network net, Settings config, double w, double spare, Lane heapRow) {
        super(key, w);
        this.net = net; this.heapRow = heapRow; this.heap = heapRow != null;
        list = net.shape() == Shape.LIST; graph = net.shape() == Shape.GRAPH;
        routes = new EdgeRoutes(net);
        int n = net.nodes().size();
        if (n == 0) { height = 80; links = List.of(); return; }
        for (var e : net.edges()) {
            arcs.add(new Pair(e.from(), e.to()));
            if (!Forest.isThread(net,e) && !e.label().equals("prev") && !e.label().equals("random") && !outgoing.add(e.from()))
                multipleChildren.add(e.from());
        }
        for (var entry : net.pointers().entrySet()) {
            pointers.computeIfAbsent(entry.getValue(), i -> new ArrayList<>()).add(entry.getKey());
        }
        int depth = pointers.values().stream().mapToInt(List::size).max().orElse(0);
        if (graph || list && depth > 0) depth = Math.max(depth, 2);
        double top = 31 + (depth > 0 ? depth * 16 + 12 : 0);
        Forest forest = !list && !graph ? new Forest(net, key, config) : null;
        boolean dense = forest != null && forest.levels > 4 && spare < 340;
        double heightNode = list ? 47 : heap || dense ? 32 : net.shape() == Shape.RECURSION ? 31 : 37;
        double maxWidth = 0, totalWidth = 0;
        var sizes = new HashMap<Integer,Double>();
        for (Vertex v : net.nodes()) {
            String label = display(v);
            double minWidth = list ? max(35, Ink.tokenWidth(identity(v)) + 8) : heightNode;
            double cw = max(minWidth, Ink.valueWidth(label, 14, true, 155) + 14);
            sizes.put(v.id(), cw);
            maxWidth = max(maxWidth, cw);
            totalWidth += cw;
        }

        if (list) {
            // A dummy head or a single large integer must not widen every other node.
            double gap = clamp((w - totalWidth - 14) / max(1, n - 1), 32, 62);
            double occupied = totalWidth + (n - 1) * gap;
            width = max(w, occupied + 14);
            double foot = 6 + (routes.rows == 0 ? 0 : 12 + 20 * routes.rows);
            // Keep the chain still as temporary references appear and disappear above and below it.
            double reserve = min(max(102, max(top, foot)), (spare - heightNode) * .5);
            if (spare >= 190) reserve = max(reserve, 94);
            if (spare < 190 && top <= 75 && foot <= 38) {
                // A compact list under companion rows still needs room for two pointers and a bypass.
                top = 75; foot = 38;
            } else if (top <= reserve && foot <= reserve + 2) top = foot = reserve;
            double x = (width - occupied) / 2, cy = top + heightNode / 2;
            for (Vertex v : net.nodes()) {
                double cw = sizes.get(v.id());
                insert(v, x + cw / 2, cy, cw, heightNode);
                x += cw + gap;
            }
            height = top + heightNode + foot;
        } else if (graph) {
            double rx = min((width - maxWidth - 32) / 2, max(172, n * 35.0));
            double loops = routes.rows > 0 ? 12 + routes.rows * 20 : 0;
            double ry = clamp((spare - top - heightNode - 16 - loops) / 2, max(48, n * 9), max(132, n * 11));
            rx = max(rx, n * (maxWidth + 29) / (2 * PI));
            width = max(w, rx * 2 + maxWidth + 32);
            height = 2 * ry + top + heightNode + 16 + loops;
            int i = 0;
            for (Vertex v : net.nodes()) {
                double angle = (i++ * 2.0 / n - 1) * PI;
                Point2D drag = config.moved.getOrDefault(new NodeKey(key, v.id()), Point2D.ZERO);
                double cx = width / 2 + (n == 1 ? 0 : cos(angle) * rx);
                double cy = top + heightNode / 2 + (1 + sin(angle)) * ry;
                double dx = sizes.get(v.id()) / 2 + 2;
                double x = clamp(cx + drag.getX(), dx, width - dx);
                double y = clamp(cy + drag.getY(), top + heightNode / 2, height - heightNode / 2 - loops - 2);
                positions.put(v.id(), new Point2D(x - cx, y - cy));
                insert(v, x, y, sizes.get(v.id()), heightNode);
            }
        } else {
            parents.addAll(forest.parents);
            double pitch = clamp((w - 12) / max(1, forest.columns), maxWidth + 13, maxWidth + 61);
            width = max(w, pitch * forest.columns + 12);
            double step = clamp((spare - top - heightNode - 16) / max(1, forest.levels - 1),
                    heightNode + (heap ? 21 : dense ? 13 : 18), heightNode + 50);
            if (depth > 0) step = max(step, heightNode + depth * 16 + 22);
            height = top + heightNode + (forest.levels - 1) * step + (heap ? 18 : 6);
            for (var v : net.nodes()) {
                if (!forest.centers.containsKey(v.id())) continue;
                double cx = (width - pitch * forest.columns) / 2 + forest.centers.get(v.id()) * pitch;
                double cy = top + heightNode / 2 + step * forest.depths.get(v.id());
                insert(v, cx, cy, sizes.get(v.id()), heightNode);
                if (parents.contains(v.id()) && config.folded.contains(new NodeKey(key, v.id()))) folded.add(v.id());
            }
        }
        links = links(nodes);
        for (var link : links) paths.add(link.key());
    }

    private String identity(Vertex v) {
        if (v.label().equals("null")) return "";
        return "@" + v.id() + (outgoing.contains(v.id()) ? "" : " ∅");
    }

    private String display(Vertex v) {
        return net.shape() == Shape.RECURSION && v.label().endsWith(" → void")
                ? v.label().substring(0, v.label().length() - " → void".length()) : v.label();
    }

    private void insert(Vertex v, double x, double y, double w, double h) {
        nodes.put(v.id(), new Node(v, x, y, w, h));
        switch (v.mark()) {
            case ACTIVE -> focus(x, y, 10);
            case FOCUS -> focus(x, y, 7);
            case PATH -> focus(x, y, 4);
            default -> { if (pointers.containsKey(v.id())) focus(x, y, 3); }
        }
    }

    @Override void paint(Ink p, Block old, double part) {
        NetworkBlock prev = (NetworkBlock) old;
        String hint = list ? "@ 节点编号    ∅ 无后继" : graph ? "拖动顶点调整布局" : heap ? "小字为数组下标" : "点击节点折叠 / 展开";
        p.caption(net.name(), hint, width, p.muted);
        pose = prev != null && part < 1 ? new Pose() : null;
        if (nodes.isEmpty()) p.center("空", width / 2, 52, 13, false, p.muted, width);
        Map<Integer,Node> shown = nodes;
        if (pose != null) {
            shown = pose.geometry;
            Map<Integer,Node> last = prev.drawnNodes();
            for (Node n : nodes.values()) {
                int id = n.v.id();
                Node a = last.get(id);
                if (graph && prev.graph && !Objects.equals(positions.get(id), prev.positions.get(id))) a = n;
                if (a == null && !list) {
                    for (var e : net.edges()) if (e.to() == id) { a = last.get(e.from()); break; }
                }
                if (a == null) a = n.at(n.x, n.y - (list ? 42 : 25));
                double yy = mix(a.y, n.y, part);
                if (list && last.containsKey(id) && n.v.mark() == Mark.ACTIVE && abs(a.x - n.x) > 48) {
                    int labels = pointers.getOrDefault(id, List.of()).size();
                    double room = yy - n.h / 2 - 16 * labels - 33;
                    yy -= max(0, min(room, min(52, abs(a.x - n.x) / 2))) * sin(PI * part);
                }
                shown.put(id, new Node(n.v, mix(a.x, n.x, part), yy,
                        mix(a.w, n.w, part), mix(a.h, n.h, part)));
                pose.opacity.put(id, mix(prev.drawnAlpha(id), 1, part));
            }
            connect(p, prev, shown, part);
        }
        for (int pass = 0; pass < 2; pass++) for (var link : drawnLinks()) {
            if (pass == 1 && link.label.isEmpty()) continue;
            double alpha = pose == null ? 1 : pose.linkAlpha.getOrDefault(link.key(), 1d);
            if (alpha < 1) { p.gc.save(); p.gc.setGlobalAlpha(alpha); }
            drawEdge(p, link, pass == 1);
            if (alpha < 1) p.gc.restore();
        }
        if (pose != null) {
            p.gc.save();
            for (Node n : prev.drawnValues().values()) if (!nodes.containsKey(n.v.id())) {
                p.gc.setGlobalAlpha(prev.drawnAlpha(n.v.id()) * max(0, 1 - part * (list ? 1.42 : 1)));
                prev.drawNode(p, n.at(n.x + 5 * part, n.y - (list ? 42 : 21) * part));
            }
            p.gc.restore();
        }
        Move swap = Move.between(prev == null ? null : prev.heapRow, heapRow);
        if (swap != null && !(shown.containsKey(swap.a()) && shown.containsKey(swap.b()) &&
                prev.nodes.containsKey(swap.a()) && prev.nodes.containsKey(swap.b()))) swap = null;
        if (heap) heapSlots(p, shown);
        // Lift the moving list node above its neighbours during a reorder.
        for (int pass = 0; pass < (list && pose != null ? 2 : 1); pass++) for (Node n : shown.values()) {
            if (list && pose != null && (n.v.mark() == Mark.ACTIVE) != (pass == 1)) continue;
            int id = n.v.id();
            if (swap != null && (id == swap.a() || id == swap.b())) continue;
            Node body = n;
            if (pose != null && heap && prev.drawnValues().containsKey(id)) {
                Node start = prev.drawnValues().get(id), end = nodes.get(id);
                body = n.at(mix(start.x, end.x, part), mix(start.y, end.y, part));
            }
            if (pose != null) pose.values.put(id, body);
            double alpha = drawnAlpha(id);
            if (alpha < 1) { p.gc.save(); p.gc.setGlobalAlpha(alpha); }
            Node prior = pose != null && (list || heap) ? prev.drawnValues().get(id) : null;
            drawNode(p, body, prior == null ? null : prev.display(prior.v), part);
            if (alpha < 1) p.gc.restore();
        }
        if (swap != null) {
            heapMove(p, prev, swap.a(), swap.b(), part, swap.reverse());
            heapMove(p, prev, swap.b(), swap.a(), part, swap.reverse());
        }
        for (var e : pointers.entrySet()) {
            Node n = shown.get(e.getKey());
            if (n == null) continue;
            int i = 0;
            for (String name : e.getValue()) {
                double tx = n.x, ty = n.y - n.h / 2 - 3;
                double labelY = ty - 19 - i * 16;
                if (prev != null) {
                    Integer oldId = prev.net.pointers().get(name);
                    Node before = oldId == null ? null : prev.drawnNodes().get(oldId);
                    if (before != null) {
                        Marker last = prev.pose == null ? null : prev.pose.markers.get(name);
                        Node target = nodes.get(n.v.id());
                        double previousY = before.y - before.h / 2 - 3;
                        double endY = target.y - target.h / 2 - 3;
                        int oldSlot = prev.pointers.get(oldId).indexOf(name);
                        tx = mix(last == null ? before.x : last.x, target.x, part);
                        ty = mix(last == null ? previousY : last.y, endY, part);
                        labelY = mix(last == null ? previousY - 19 - 16 * oldSlot : last.label, endY - 19 - i * 16, part);
                        if (list) {
                            // The pointer tip follows the lifted node, including the peak of its arc.
                            if (oldId == n.v.id()) tx = n.x;
                            ty = min(ty, n.y - n.h / 2 - 3);
                            labelY = min(labelY, ty - 19 - mix(oldSlot, i, part) * 16);
                        }
                    }
                }
                if (pose != null) pose.markers.put(name, new Marker(tx, ty, labelY));
                Color color = p.pointer(name, i);
                double span = min(100, n.w + 27);
                double opacity = drawnAlpha(n.v.id());
                if (opacity < 1) { p.gc.save(); p.gc.setGlobalAlpha(opacity); }
                if (graph || list) {
                    double plate = min(span, Ink.length(name, 13, true) + 8);
                    p.box(tx - plate / 2, labelY - 8, plate, 16, 3, p.bg, null, 0);
                }
                p.center(name, tx, labelY, 13, true, color, span);
                if (i++ == 0) p.arrow(tx, ty - 10, tx, ty, color, 1.6, 6);
                if (opacity < 1) p.gc.restore();
            }
        }
    }

    /** The tree links and indices belong to the slots. Moving values are painted above both. */
    private void heapSlots(Ink p, Map<Integer,Node> shown) {
        p.gc.save();
        p.gc.setLineDashes(3, 4);
        for (Node n : shown.values()) {
            if (!p.visible(n.x - n.w, n.y - n.h, n.w * 2, n.h * 2)) continue;
            p.box(n.x - n.w / 2 + 1, n.y - n.h / 2 + 1, n.w - 2, n.h - 2, n.h / 2,
                    p.bg, p.line, 1.2);
            String id = String.valueOf(n.v.id());
            double pad = Ink.tokenWidth(id) + 4;
            double y = n.y + n.h / 2 + 9;
            p.box(n.x - pad / 2, y - 7, pad, 14, 2, p.bg, null, 0);
            p.value(id, n.x, y, 12, false, p.muted, pad);
        }
        p.gc.restore();
    }

    /** Keep both ends attached during a relayout. Link colours are read from the incoming semantic state. */
    private void connect(Ink p, NetworkBlock prev, Map<Integer, Node> shown, double part) {
        pose.links = links(shown);
        List<Link> before = prev.drawnLinks();
        Set<LinkKey> rewired = new HashSet<>();
        if (list) {
            Map<Integer,Node> projected = new HashMap<>(shown);
            for (Node n : prev.drawnNodes().values()) if (!shown.containsKey(n.v.id()))
                projected.put(n.v.id(), n.at(n.x + 5 * part, n.y - 42 * part));
            if (part > 0) before = prev.links(projected);
            Map<LinkKey,Link> matching = new HashMap<>();
            Map<Port,Link> bridges = new HashMap<>();
            for (var link : before) {
                matching.put(link.key(), link);
                if (link.wire.mode() == Wire.Mode.BRIDGE && !link.label.isEmpty())
                    bridges.put(new Port(link.edge.from(), link.label), link);
            }
            for (int i = 0; i < pose.links.size(); i++) {
                Link next = pose.links.get(i);
                Link last = matching.get(next.key());
                if (last == null && next.wire.mode() == Wire.Mode.BRIDGE && !next.label.isEmpty()) {
                    // The same next/prev field is being redirected. Swing its arrow rather than duplicating it.
                    last = bridges.get(new Port(next.edge.from(), next.label));
                    if (last != null && !paths.contains(last.key())) {
                        rewired.add(last.key()); rewired.add(next.key());
                    } else last = null;
                }
                if (last != null) pose.links.set(i, interpolate(last, next, part));
            }
        }
        p.gc.save();
        for (var link : before) {
            if (!paths.contains(link.key()) && !rewired.contains(link.key())) {
                LinkKey old = link.key();
                boolean open = list && old.route == Wire.Mode.LINE && paths.contains(
                        new LinkKey(old.from, old.to, old.name, old.directed, Wire.Mode.BRIDGE));
                p.gc.setGlobalAlpha(prev.alpha(old) * max(0, 1 - part * (open ? 2.3 : 1)));
                drawEdge(p, link, false);
                drawEdge(p, link, true);
            }
        }
        p.gc.restore();
        for (var link : pose.links) {
            LinkKey key = link.key();
            if (rewired.contains(key)) continue;
            // A detached body must clear the gap before its neighbours get a straight connecting line.
            boolean settle = list && key.route == Wire.Mode.LINE && prev.paths.contains(
                    new LinkKey(key.from, key.to, key.name, key.directed, Wire.Mode.BRIDGE));
            boolean open = list && key.route == Wire.Mode.BRIDGE && prev.paths.contains(
                    new LinkKey(key.from, key.to, key.name, key.directed, Wire.Mode.LINE));
            double elapsed = settle ? clamp((part - .36) / .64, 0, 1) : open ? min(1, part * 1.8) : part;
            double alpha = mix(prev.alpha(key), 1, elapsed);
            if (alpha < 1) pose.linkAlpha.put(key, alpha);
        }
    }

    private static Link interpolate(Link old, Link next, double t) {
        Wire a = old.wire, b = next.wire;
        double lift = old.edge.to() == next.edge.to() ? 0 : 9 * sin(t * PI);
        double x = mix(old.labelX, next.labelX, t), y = mix(old.labelY, next.labelY, t);
        Wire w = new Wire(b.mode(), mix(a.x0(), b.x0(), t), mix(a.y0(), b.y0(), t),
                mix(a.x1(), b.x1(), t), mix(a.y1(), b.y1(), t) + lift,
                mix(a.cx(), b.cx(), t), mix(a.cy(), b.cy(), t), x, y, b.shiftX(), b.shiftY());
        return new Link(next.edge, w, next.label, x, y, next.width);
    }

    private void heapMove(Ink p, NetworkBlock prev, int id, int sourceId, double part, boolean reverse) {
        Node target = nodes.get(id), start = prev.drawnValues().get(sourceId);
        double dx = target.x - start.x, dy = target.y - start.y;
        double curve = (reverse ? -24 : 24) * sin(part * PI) / max(48, hypot(dx, dy));
        Node body = target.at(mix(start.x, target.x, part) + dy * curve, mix(start.y, target.y, part) - dx * curve);
        if (pose != null) pose.values.put(id, body);
        drawNode(p, body);
    }

    /** Place edge labels clear of crossing links. Active edges get the first choice. */
    private List<Link> links(Map<Integer,Node> shown) {
        List<Link> result = new ArrayList<>();
        List<double[]> used = new ArrayList<>();
        if (graph) for (Node n : shown.values()) used.add(new double[]{n.x, n.y, n.w / 2 + 3, n.h / 2 + 3});
        for (int pass = 0; pass < 2; pass++) for (Edge e : net.edges()) {
            if ((pass == 0) != (e.mark() == Mark.NORMAL || e.mark() == Mark.MUTED)) continue;
            Node a = shown.get(e.from()), b = shown.get(e.to());
            if (a == null || b == null) continue;
            Wire wire = wire(a, b, e);
            if (wire == null) continue;
            if (list && wire.mode() == Wire.Mode.BRIDGE) {
                used.add(new double[]{wire.x0(), (wire.y0() + wire.cy()) * .5, 2, abs(wire.y0() - wire.cy()) * .5});
                used.add(new double[]{wire.x1(), (wire.y1() + wire.cy()) * .5, 2, abs(wire.y1() - wire.cy()) * .5});
            }
            String label = e.label();
            if (net.shape() == Shape.TREE && (heap || multipleChildren.contains(e.from())) &&
                    (label.equals("L") || label.equals("R"))) label = "";
            double w = label.isEmpty() ? 0 : Ink.valueWidth(label, 12, false, list ? 60 : 150) + 6;
            result.add(new Link(e, wire, label, wire.labelX(), wire.labelY(), w));
        }
        if (!graph && !list) return result;
        int[] offsets = {0, 1, -1, 2, -2, 3, -3};
        for (int i = result.size() - 1; i >= 0; i--) {
            var v = result.get(i);
            if (v.label.isEmpty() || v.wire.shiftX() == 0 && v.wire.shiftY() == 0) continue;
            search: for (int k : offsets) {
                double px = v.labelX + v.wire.shiftX() * k, py = v.labelY + v.wire.shiftY() * k;
                if (px < v.width / 2 || px > width - v.width / 2 || py < 23 || py > height - 6) continue;
                for (var rect : used) if (abs(px - rect[0]) < rect[2] + v.width / 2 && abs(py - rect[1]) < rect[3] + 8)
                    continue search;
                result.set(i, new Link(v.edge, v.wire, v.label, px, py, v.width));
                used.add(new double[]{px, py, v.width / 2 + 1, 9});
                break;
            }
        }
        return result;
    }

    private static void drawEdge(Ink p, Link link, boolean label) {
        var e = link.edge;
        var line = link.wire;
        Color c = link.plain() ? e.mark() == Mark.MUTED ? p.line : p.dim : p.mark(e.mark());
        if (label) {
            if (link.label.isEmpty() || !p.visible(link.labelX - link.width / 2, link.labelY - 8, link.width, 16)) return;
            p.box(link.labelX - link.width / 2, link.labelY - 8, link.width, 16, 3, p.bg, null, 0);
            p.value(link.label, link.labelX, link.labelY, 12, false, link.plain() ? p.muted : c, link.width - 2);
        } else {
            if (line.mode() == Wire.Mode.LINE &&
                    !p.visible(min(line.x0(), line.x1()) - 5, min(line.y0(), line.y1()) - 5,
                            abs(line.x1() - line.x0()) + 10, abs(line.y1() - line.y0()) + 10)) return;
            line.draw(p, e.directed(), c, link.plain() ? 1.4 : 2.4);
        }
    }

    private Wire wire(Node a, Node b, Edge e) {
        if (a == b || list && routes.row(e) >= 0) {
            double y = a.y + a.h / 2 + 2, by = max(y, b.y + b.h / 2 + 2) + 19 + max(0, routes.row(e)) * 20;
            double x1 = a.x + routes.from(e) * a.w, x2 = b.x + routes.to(e) * b.w;
            double lx = (x1 + x2) / 2;
            if (a == b) {
                double distance = abs(x2 - x1) * .5 + 6 + Ink.tokenWidth(e.label()) * .5;
                lx += lx < width / 2 ? distance : -distance;
            }
            return new Wire(Wire.Mode.BRIDGE, x1, y, x2, b.y + b.h / 2 + 2, 0, by, lx, by,
                    a == b ? 0 : min(21, abs(x2 - x1) * .12), 0);
        }
        double dx = b.x - a.x, dy = b.y - a.y, dist = hypot(dx, dy);
        if (dist < 1) return null;
        double ux = dx / dist, uy = dy / dist;
        double off = list && e.directed() && arcs.contains(new Pair(b.v.id(), a.v.id())) ? -8 : 0;
        double r1 = inset(a, ux, uy) + 1, r2 = inset(b, ux, uy) + 2;
        if (dist <= r1 + r2) return null;
        double x0 = a.x + ux * r1 - uy * off, y0 = a.y + uy * r1 + ux * off;
        double x1 = b.x - ux * r2 - uy * off, y1 = b.y - uy * r2 + ux * off;
        double lx = (x0 + x1) / 2, ly = (y0 + y1) / 2, cx = 0, cy = 0;
        // Leave the original downward child links visible while a Morris thread is active.
        double bend = graph ? routes.bend(e) : 0;
        if (Forest.isThread(net,e)) {
            double side = lx < width * .5 ? 1 : -1;
            bend = side * min(56, max(29, dist * .24));
        }
        if (bend != 0) {
            cx = lx - uy * bend * 2; cy = ly + ux * bend * 2;
            x0 = endpoint(a, cx, cy, true, 1); y0 = endpoint(a, cx, cy, false, 1);
            x1 = endpoint(b, cx, cy, true, 2); y1 = endpoint(b, cx, cy, false, 2);
            lx = (x0 + 2 * cx + x1) * .25; ly = (y0 + 2 * cy + y1) * .25;
        }
        if (list) ly += ux * off > 0 ? 11 : -11;
        if (net.shape() == Shape.TREE && (e.label().equals("L") || e.label().equals("R")))
            lx += e.label().equals("L") ? -14 : 14;
        return new Wire(bend == 0 ? Wire.Mode.LINE : Wire.Mode.CURVE, x0, y0, x1, y1, cx, cy, lx, ly,
                graph ? (x1 - x0) * .14 : 0, graph ? (y1 - y0) * .14 : 0);
    }

    private double endpoint(Node n, double cx, double cy, boolean horizontal, int pad) {
        double dx = cx - n.x, dy = cy - n.y, len = max(.001, hypot(dx, dy));
        double t = (inset(n, dx / len, dy / len) + pad) / len;
        return horizontal ? n.x + dx * t : n.y + dy * t;
    }

    private double inset(Node n, double ux, double uy) {
        if (!list && n.w == n.h && net.shape() != Shape.RECURSION) return n.h / 2;
        return min(n.w / (2 * abs(ux)), n.h / (2 * abs(uy)));
    }

    private void drawNode(Ink p, Node n) { drawNode(p, n, null, 1); }

    private void drawNode(Ink p, Node n, String before, double part) {
        if (!p.visible(n.x - n.w, n.y - n.h, n.w * 2, n.h * 2)) return;
        var mark = n.v.mark();
        Color edge = p.mark(mark);
        boolean normal = mark == Mark.NORMAL || mark == Mark.MUTED;
        Color fill = normal ? p.surface : p.surface.interpolate(edge, .17);
        Color fg = normal ? mark == Mark.MUTED ? p.dim : p.text : edge;
        if (mark == Mark.BLACK || mark == Mark.RED) {
            fill = mark == Mark.BLACK ? edge : Color.web("#bd3756");
            edge = mark == Mark.BLACK ? p.dim : p.red;
            fg = Color.WHITE;
        }
        double corner = list || net.shape() == Shape.RECURSION ? 6 : n.h / 2;
        p.box(n.x - n.w / 2, n.y - n.h / 2, n.w, n.h, corner, fill, edge, normal ? 1.35 : 2.1);
        boolean numbered = list && !n.v.label().equals("null");
        p.update(display(n.v), before, n.x, n.y - (numbered ? 8 : 0), 15, true, fg, n.w - 8, 6, part);
        if (numbered) p.value(identity(n.v), n.x, n.y + 10, 12, false, p.muted, n.w - 4);
        if (folded.contains(n.v.id())) {
            double x = n.x + n.w / 2 - 1, y = n.y + n.h / 2 - 3;
            p.dot(x, y, 7, p.blue); p.line(x - 3, y, x + 3, y, p.bg, 1.4); p.line(x, y - 3, x, y + 3, p.bg, 1.4);
        }
    }

    @Override Hit hit(double x, double y) {
        for (var n : drawnNodes().values()) {
            if (abs(n.x - x) <= n.w / 2 + 3 && abs(n.y - y) <= n.h / 2 + 3) {
                String info = list && n.v.label().equals("null") ? "null  ·  空引用" :
                        (list ? "@" : "#") + n.v.id() + "   " + Ink.readable(n.v.label());
                if (list || graph) {
                    var refs = new StringJoiner("    ");
                    for (var e : net.edges()) {
                        if (e.from() != n.v.id() && (e.directed() || e.to() != n.v.id())) continue;
                        int to = e.from() == n.v.id() ? e.to() : e.from();
                        String target = list && nodes.containsKey(to) && nodes.get(to).v.label().equals("null") ?
                                "null" : (list ? "@" : "#") + to;
                        refs.add((e.label().isBlank() ? "" : e.label() + " ") + "→ " + target);
                    }
                    if (list && !n.v.label().equals("null") && !outgoing.contains(n.v.id())) refs.add("next → null");
                    if (refs.length() > 0) info += "\n" + refs;
                }
                Node target = nodes.get(n.v.id());
                Point2D drag = graph ? positions.get(n.v.id()).add(n.x - target.x, n.y - target.y) : null;
                return new Hit(info, new NodeKey(key, n.v.id()), graph, parents.contains(n.v.id()), drag,
                        new VisualBoard.Selection(net.name(), n.v.id(), null, n.v.label()));
            }
        }
        double threshold = 5.5;
        Link selected = null;
        for (Link link : drawnLinks().reversed()) {
            if (link.width > 0 && abs(link.labelX - x) <= link.width / 2 && abs(link.labelY - y) < 8) {
                selected = link; break;
            }
            double dist = link.wire.distance(x, y);
            if (dist < threshold) { selected = link; threshold = dist; }
        }
        if (selected == null) return null;
        var e = selected.edge;
        String symbol = list ? "@" : "#";
        String info = symbol + e.from() + (e.directed() ? " → " : " — ") + symbol + e.to();
        if (!e.label().isEmpty()) info += "   " + e.label();
        return new Hit(info, null, false, false, null,
                new VisualBoard.Selection(net.name(), e.from(), e.to(), e.label()));
    }
}
