package cn.algostudio.renderer;

import cn.algostudio.core.Board;
import javafx.geometry.Point2D;

import java.util.*;

/** Immutable target layout plus a transient last pose for interrupted motion. Algorithm state stays intact. */
abstract class Block {
    record NodeKey(String network, int id) {}
    record Hit(String info, NodeKey node, boolean drag, boolean toggle, Point2D offset, VisualBoard.Selection selection) {
        Hit(String info) { this(info, null, false, false, null, null); }
    }
    static final class Settings {
        boolean bars;
        int graphView;
        final Map<NodeKey,Point2D> moved = new HashMap<>();
        final Set<NodeKey> folded = new HashSet<>();
        final Map<String,Double> held = new HashMap<>();
        void clear() { moved.clear(); folded.clear(); held.clear(); }
    }

    final String key;
    double width, height;
    Point2D focus;
    int priority;
    double left, top;
    private double drawnLeft, drawnTop;
    private boolean moving;

    Block(String key, double width) {
        this.key = key;
        this.width = width;
    }

    void focus(double x, double y, int importance) {
        if (priority < importance) {
            focus = new Point2D(x, y);
            priority = importance;
        }
    }

    abstract void paint(Ink ink, Block old, double part);
    abstract Hit hit(double x, double y);

    /** Validate the two values in both directions. Consecutive swaps can have different index pairs. */
    record Move(int a, int b, boolean reverse) {
        private static boolean matches(Board.Lane before, Board.Lane after, Board.Lane marker) {
            int a = marker.a(), b = marker.b();
            var old = before.values(); var values = after.values();
            return a >= 0 && b >= 0 && a != b && Math.max(a, b) < Math.min(old.size(), values.size())
                    && old.get(a).equals(values.get(b)) && old.get(b).equals(values.get(a));
        }
        static Move between(Board.Lane before, Board.Lane after) {
            if (before == null || after == null) return null;
            if (matches(before, after, after)) return new Move(after.a(), after.b(), false);
            if (matches(before, after, before) && !before.values().equals(after.values()))
                return new Move(before.a(), before.b(), true);
            return null;
        }
    }

    static double mix(double a, double b, double t) { return t == 0 ? a : t == 1 ? b : a + (b - a) * t; }
    static double clamp(double v, double lo, double hi) { return Math.max(lo, Math.min(v, hi)); }

    /** Two short companion lanes share a header line, leaving the graph or call tree room. */
    private static final class Beside extends Block {
        final Block a, b;
        final double split;
        Beside(Block a, Block b, double width) {
            super(a.key + "+" + b.key, width);
            this.a = a; this.b = b;
            split = width - b.width;
            height = Math.max(a.height, b.height);
            if (a.focus != null) focus(a.focus.getX(), a.focus.getY(), a.priority);
            if (b.focus != null) focus(split + b.focus.getX(), b.focus.getY(), b.priority);
        }
        @Override Hit hit(double x, double y) {
            return x < split ? a.hit(x,y) : b.hit(x-split,y);
        }
        @Override void paint(Ink p, Block old, double part) {
            Beside last = (Beside)old;
            a.paint(p, last == null ? null : last.a, part);
            p.gc.save(); p.gc.translate(split, 0);
            p.left -= split; p.right -= split;
            b.paint(p, last == null ? null : last.b, part);
            p.gc.restore(); p.left += split; p.right += split;
        }
    }

    static final class Plan {
        final List<Block> blocks = new ArrayList<>();
        final Map<String,Block> byKey = new HashMap<>();
        double width, height;
        Point2D focus;
        private int priority;
        private final double margin;
        private final Map<String,Double> held;

        Plan(Board board, double availableW, double availableH, Settings settings) {
            int count = board.lanes().size() + board.networks().size() + board.grids().size();
            int heaps = 0;
            for (var lane : board.lanes()) if (lane.kind() == Board.Kind.HEAP) heaps++;
            count += heaps;
            boolean compact = count >= 3 || count == 1 && availableH < 235 || availableH / Math.max(1, count) < 160 ||
                    count >= 2 && availableH < 440 && board.networks().stream().anyMatch(
                            n -> n.shape() == Board.Shape.TRIE || n.shape() == Board.Shape.RECURSION);
            margin = compact ? count == 1 ? 8 : 15 : 21;
            held = settings.held;
            double inner = Math.max(344, availableW - margin * 2);
            int n = 0;
            for (var lane : board.lanes()) {
                String key = "row" + n++ + lane.kind() + lane.name();
                blocks.add(new RowBlock(key, lane, board, inner, settings.bars, compact, count == 1));
                if (lane.kind() == Board.Kind.HEAP) blocks.add(NetworkBlock.heap(key + "tree", lane, inner, settings));
            }
            if (heaps > 0 && inner >= 390 && board.networks().isEmpty() && board.grids().isEmpty())
                arrangeHeaps(board, heaps, inner, settings);
            if (board.lanes().size() >= 2 && !board.networks().isEmpty() && inner >= 395) {
                var a = board.lanes().getFirst();
                var b = board.lanes().get(1);
                if (b.kind() == Board.Kind.RESULT && (a.kind() == Board.Kind.PATH ||
                        a.kind() == Board.Kind.QUEUE || a.kind() == Board.Kind.DISTANCE)) {
                    double size = a.kind() == Board.Kind.PATH ? Math.min(148, inner * .28) : inner * .48;
                    var left = new RowBlock(blocks.getFirst().key, a, board, size, settings.bars, true, false);
                    var right = new RowBlock(blocks.get(1).key, b, board, inner - size - 22, settings.bars, true, false);
                    if (left.width + right.width + 18 <= inner) {
                        blocks.set(0, new Beside(left, right, inner)); blocks.remove(1);
                    }
                }
            }
            n = 0;
            for (var grid : board.grids())
                blocks.add(new GridBlock("grid" + n++ + grid.name(), grid, inner, compact));
            n = 0;
            for (var net : board.networks()) {
                String key = "net" + n++ + net.shape() + net.name();
                double spare = availableH - margin * 2;
                for (var block : blocks) spare -= block.height + 15;
                int remaining = board.networks().size() - n + 1;
                blocks.add(NetworkBlock.build(key, net, settings, inner, Math.max(150, (spare + 15) / remaining - 15)));
            }
            double gap = compact ? 12 : 24;
            double bodyHeight = Math.max(0, blocks.size() - 1) * gap;
            for (var block : blocks) {
                bodyHeight += block.height;
                width = Math.max(block.width, width);
                byKey.put(block.key, block);
            }
            if (blocks.size() > 1) {
                gap += clamp((availableH - bodyHeight - 2 * margin) / (blocks.size() - 1), 0, compact ? 15 : 26);
            }
            width += margin * 2;
            double y = margin;
            for (var block : blocks) {
                block.left = (width - block.width) / 2;
                block.top = y;
                y += block.height + gap;
                if (block.focus != null && priority < block.priority) {
                    focus = block.focus.add(block.left, block.top);
                    priority = block.priority;
                }
            }
            height = blocks.isEmpty() ? 1 : y - gap + margin;
        }

        // In a double-heap lesson the roots are read together. Keep each tree under its own array.
        // Fall back to separate full-width rows when a long sequence would overlap its neighbour.
        private void arrangeHeaps(Board board, int heaps, double inner, Settings settings) {
            var lanes = board.lanes();
            boolean companions = lanes.size() == heaps + 2 && lanes.getFirst().kind() == Board.Kind.ARRAY &&
                    lanes.getLast().kind() == Board.Kind.RESULT;
            if (!companions && lanes.size() != heaps) return;
            double half = (inner - 22) / 2;
            int i = companions ? 1 : 0;
            if (heaps == 2) {
                var a = lanes.get(i);
                var b = lanes.get(i + 1);
                var left = new RowBlock(blocks.get(i).key, a, board, half, settings.bars, true, false);
                var right = new RowBlock(blocks.get(i+2).key, b, board, half, settings.bars, true, false);
                var first = NetworkBlock.heap(blocks.get(i+1).key, a, half, settings);
                var second = NetworkBlock.heap(blocks.get(i+3).key, b, half, settings);
                if (Math.max(left.width,first.width) <= half + 2 && Math.max(right.width,second.width) <= half + 2) {
                    blocks.subList(i,i+4).clear();
                    blocks.add(i, new Beside(left,right,inner));
                    blocks.add(i+1, new Beside(first,second,inner));
                }
            }
            if (companions) {
                var input = new RowBlock(blocks.getFirst().key,lanes.getFirst(),board,half,settings.bars,true,false);
                var output = new RowBlock(blocks.getLast().key,lanes.getLast(),board,half,settings.bars,true,false);
                if (input.width + output.width + 18 <= inner) {
                    blocks.set(0,new Beside(input,output,inner)); blocks.removeLast();
                }
            }
        }

        // Preserve lanes of different lengths. Before manual pan, anchor each at its own emphasis
        // (for instance the top of a long stack below an even longer temperatures array).
        void hold(double x0, double x1) {
            held.clear();
            for (Block b : blocks) held.put(b.key, pinnedX(b, x0, x1, true));
        }

        private double pinnedX(Block b, double x0, double x1, boolean follow) {
            double visible = x1 - x0;
            if (width <= visible || b.width + margin * 2 >= width - 1) return b.left;
            if (b.width <= visible) {
                if (follow) return (x0 + x1 - b.width) / 2;
                double pad = .38 * b.width;
                return clamp(held.getOrDefault(b.key, b.left), x0 - pad, x1 + pad - b.width);
            }
            double requested;
            if (!follow) requested = held.getOrDefault(b.key, b.left);
            else if (b.focus != null) requested = (x0 + x1) / 2 - b.focus.getX();
            else requested = x0 + margin - clamp(x0 / (width - visible), 0, 1) * (b.width + 2 * margin - visible);
            return clamp(requested, x1 - b.width - margin, x0 + margin);
        }

        Hit hit(double x, double y, double x0, double x1, boolean pin) {
            for (var b : blocks) {
                double px = x - (b.moving ? b.drawnLeft : pinnedX(b, x0, x1, pin));
                double py = y - (b.moving ? b.drawnTop : b.top);
                if (px >= 0 && py >= 0 && px <= b.width && py <= b.height) {
                    Hit target = b.hit(px, py);
                    if (target != null) return target;
                }
            }
            return null;
        }

        void paint(Ink p, Plan previous, double part, double x0, double y0, double x1, double y1, boolean pin) {
            for (Block b : blocks) {
                Block old = previous == null ? null : previous.byKey.get(b.key);
                if (old != null && b.getClass() != old.getClass()) old = null;
                double nx = pinnedX(b, x0, x1, pin);
                double x = old == null ? nx : mix(old.moving ? old.drawnLeft : previous.pinnedX(old, x0, x1, pin), nx, part);
                double y = old == null ? b.top : mix(old.moving ? old.drawnTop : old.top, b.top, part);
                b.drawnLeft = x; b.drawnTop = y; b.moving = old != null && part < 1;
                if (x - 40 > x1 || y - 40 > y1 || x + b.width + 40 < x0 || y + b.height + 40 < y0) continue;
                p.left = x0 - x; p.top = y0 - y; p.right = x1 - x; p.bottom = y1 - y;
                p.gc.save();
                p.gc.translate(x, y);
                b.paint(p, old, part);
                p.gc.restore();
            }
        }
    }
}
