package cn.algostudio.renderer;

import cn.algostudio.core.Board;
import cn.algostudio.core.Board.*;
import javafx.scene.paint.Color;

import java.util.*;

import static java.lang.Math.*;

/** An indexed row, a deque, a stack, a map, or a compact one-dimensional DP table. */
final class RowBlock extends Block {
    private final Lane row;
    private final int n;
    private final Set<Integer> active, deps, done;
    private final boolean bars, stack, hash, indexed, jump, search, window, compact, solo;
    private final double pitch, x0, y, h, cell, base, minVal, maxVal, dependency;
    private final List<String> pair;
    private final Token[] tokens;
    private record Token(String value, String extra) {}
    private final List<Flag> flags = new ArrayList<>();
    private final double[] heights;
    private final int from, to;
    private record Flag(String key, int at, int color, int side, double x, double y) {}
    /** A one-way array copy keeps the source in place. Other .deps() arrows, e.g. DP, are only dependencies. */
    record Transfer(int source, int target, boolean reverse) {
        private static Transfer detect(Lane before, Lane after, boolean reverse) {
            if (after.active().size() != 1 || after.deps().size() != 1) return null;
            int a = after.deps().getFirst(), b = after.active().getFirst();
            if (a < 0 || b < 0 || a == b || max(a, b) >= after.values().size()) return null;
            String moved = before.values().get(a);
            if (!moved.equals(after.values().get(b)) || !moved.equals(after.values().get(a))) return null;
            // Even if two neighbours compare equal, the READ frame still identifies the source.
            if (before.values().get(b).equals(moved)) {
                boolean read = Objects.equals(before.pointers().get("源"), a) && before.active().contains(a);
                boolean shifted = Objects.equals(before.pointers().get("j"), b) &&
                        Objects.equals(after.pointers().get("j"), b) && !before.deps().equals(after.deps());
                if (!read && !shifted) return null;
            }
            return new Transfer(a, b, reverse);
        }
        static Transfer between(Lane before, Lane after) {
            if (before == null || before.kind() != Kind.ARRAY || after.kind() != Kind.ARRAY ||
                    before.values().size() != after.values().size()) return null;
            var direct = detect(before, after, false);
            return direct != null ? direct : detect(after, before, true);
        }
    }

    static boolean frontChange(Lane before, Lane after) {
        if (after.kind() != Kind.QUEUE && after.kind() != Kind.DEQUE) return false;
        int n = after.values().size(), m = before.values().size();
        if (n == m) return false;
        if (n > 1 && after.active().size() == 1) return after.active().getFirst() == 0;
        if (m > 1 && before.active().size() == 1) return before.active().getFirst() == 0;
        return after.kind() == Kind.QUEUE && n < m;
    }

    private record CursorPose(double x, double anchor, double label) {}

    /** Cache only the last displayed positions. A rapid step starts there, not at an unseen endpoint. */
    private static final class Pose {
        final double[] x, y, alpha;
        final Map<String,CursorPose> pointers = new HashMap<>();
        double cell, h, zero, rowTop;
        final double[] levels;
        Pose(int n, boolean bars) {
            x = new double[n]; y = new double[n]; alpha = new double[n];
            levels = bars ? new double[n] : null;
        }
    }
    private Pose pose;
    private double drawnX(int i) { return pose == null ? center(i) : pose.x[i]; }
    private double drawnY(int i) { return pose == null ? y : pose.y[i]; }
    private double drawnAlpha(int i) { return pose == null ? 1 : pose.alpha[i]; }
    private double drawnCell() { return pose == null ? cell : pose.cell; }
    private double drawnHeight() { return pose == null ? h : pose.h; }

    private double rowOrigin() { return pose == null ? y : pose.rowTop; }
    private double drawnZero() { return pose == null ? base : pose.zero; }
    private double level(int i) {
        return Double.isNaN(heights[i]) ? 0 : heights[i] / (maxVal - minVal) * (h - 6);
    }
    private double drawnLevel(int i) { return pose == null ? level(i) : pose.levels[i]; }

    private void remember(int i, double x, double y, double alpha) {
        if (pose == null) return;
        pose.x[i] = x; pose.y[i] = y; pose.alpha[i] = alpha;
    }

    RowBlock(String key, Lane row, Board board, double available, boolean showBars, boolean compact, boolean solo) {
        super(key, available);
        this.row = row;
        this.compact = compact;
        this.solo = solo;
        n = row.values().size();
        active = new HashSet<>(row.active()); deps = new HashSet<>(row.deps()); done = new HashSet<>(row.done());
        stack = row.kind() == Kind.STACK;
        hash = row.kind() == Kind.HASH;
        indexed = switch (row.kind()) { case HASH, QUEUE, DEQUE, STACK, PATH -> false; default -> true; };
        pair = stack && row.name().contains("下标") ? board.lanes().stream().filter(l -> l.kind() == Kind.ARRAY)
                .map(Lane::values).findFirst().orElse(List.of()) : List.of();
        var pts = row.pointers();
        jump = pts.containsKey("curEnd") || pts.containsKey("farthest");
        search = pts.containsKey("left") && pts.containsKey("right") && row.kind() == Kind.ARRAY && row.lo() >= 0;
        window = row.lo() >= 0 && row.hi() >= row.lo() && !jump;
        boolean numeric = showBars && n > 0 && (row.kind() == Kind.ARRAY || row.kind() == Kind.HEAP);
        heights = numeric ? new double[n] : null;
        double low = 0, high = 0;
        double required = 0;
        tokens = hash || !pair.isEmpty() ? new Token[n] : null;
        for (int i = 0; i < n; ++i) {
            String value = row.values().get(i);
            if (tokens != null) {
                Token token = tokens[i] = split(value);
                required = max(required, Ink.tokenWidth(token.value()));
                if (token.extra() != null) required = max(required, Ink.tokenWidth(token.extra()));
            } else required = max(required, Ink.tokenWidth(value));
            if (numeric) {
                if (value.equals("·") || value.equals("—")) {
                    heights[i] = Double.NaN;
                    continue;
                }
                try {
                    double v = Double.parseDouble(value);
                    numeric = Double.isFinite(v);
                    heights[i] = v; low = min(low, v); high = max(high, v);
                } catch (NumberFormatException e) { numeric = false; }
            }
        }
        bars = numeric;
        // Scale astronomical opposite-signed values together before subtraction can overflow.
        if (numeric && !Double.isFinite(high - low)) {
            low *= .5; high *= .5;
            for (int i = 0; i < n; i++) heights[i] *= .5;
        }
        minVal = low; maxVal = high == low ? 1 : high;
        from = pts.values().stream().anyMatch(i -> i < 0) ? -1 : 0;
        to = n + ((search || pts.values().stream().anyMatch(i -> i >= n)) ? 1 : 0);
        boolean prefixDp = row.kind() == Kind.ARRAY && board.lanes().stream().anyMatch(l ->
                l.kind() == Kind.DP && l.values().size() == n + 1 && (l.name().equals("dp") || l.name().equals("memo")));
        int count = max(1, to - from + (prefixDp ? 1 : 0));
        if (indexed) required = max(required, Ink.tokenWidth(String.valueOf(n)));
        double preferred = !pair.isEmpty() ? 48 : row.kind() == Kind.STRING ? 24 : hash ? 36 : 32;
        double minWidth = max(preferred, required + 13);
        double maxWidth = max(minWidth, solo ? 68 : compact ? 49 : 56);
        pitch = clamp((available - 10) / count, minWidth, maxWidth);
        width = max(available, count * pitch + 10);
        cell = pitch - (pitch >= 46 ? 6 : 4);
        x0 = (width - count * pitch) * .5 + pitch * (.5 - from + (prefixDp ? 1 : 0));
        h = bars ? (solo && !compact ? 123 : 74) : hash || !pair.isEmpty() ? (compact ? 44 : 50)
                : solo ? compact ? 40 : 54 : compact ? 36 : 43;
        int up = 0, down = 0;
        List<Double> upper = new ArrayList<>(), lower = new ArrayList<>();
        Map<Integer,Integer> siblings = new HashMap<>(), used = new HashMap<>();
        for (var e : pts.entrySet()) {
            if (jump && isLimit(e.getKey())) continue;
            int side = below(e.getKey()) ? 1 : -1;
            siblings.merge(e.getValue() * 2 + (side > 0 ? 1 : 0), 1, Integer::sum);
        }
        int color = 0;
        for (var e : pts.entrySet().stream().sorted(Map.Entry.comparingByValue()).toList()) {
            String name = e.getKey();
            if (jump && isLimit(name)) continue;
            int idx = e.getValue();
            double fx = center(max(-1, min(idx, n)));
            int dir = below(name) ? 1 : -1;
            List<Double> tracks = dir < 0 ? upper : lower;
            int group = idx * 2 + (dir > 0 ? 1 : 0), slots = siblings.get(group);
            fx += (used.merge(group, 1, Integer::sum) - (slots + 1) * .5) * min(18, (cell - 4) / slots);
            double labelWidth = clamp(Ink.length(pointerName(name, idx), 13, true) + 8, 20, 105);
            double labelX = clamp(fx, labelWidth / 2, width - labelWidth / 2);
            int level = 0;
            while (level < tracks.size() && tracks.get(level) > labelX - labelWidth / 2) level++;
            if (level == tracks.size()) tracks.add(-1.0);
            tracks.set(level, labelX + labelWidth / 2);
            if (dir > 0) down = max(down, level + 1); else up = max(up, level + 1);
            flags.add(new Flag(name, idx, color++, dir, fx, level));
        }
        if (search || pts.containsKey("lt")) { up = max(2, up); down = max(1, down); }
        if (row.kind() == Kind.DP || jump) down = max(1, down);
        int jumps = pts.containsKey("curEnd") ? 2 : jump ? 1 : 0;
        boolean hasLinks = row.kind() == Kind.DP || row.kind() == Kind.DISTANCE ||
                row.kind() == Kind.RESULT && board.lanes().stream().anyMatch(l -> l.kind() == Kind.DISTANCE) ||
                !deps.isEmpty() || pts.containsKey("源");
        dependency = hasLinks ? (compact ? 24 : 34) : 0;
        y = (compact ? 28 : 38) + (jump ? jumps * 28 + 7 : 0) + (up == 0 ? 0 : up * 18 + 13) +
                dependency + (window ? 9 : 0) + (bars ? 12 : 0);
        base = y + (h - 6) * (maxVal / (maxVal - minVal)) + 3;
        height = y + h + (indexed ? 23 : 4) + (down == 0 ? 0 : down * 19 + 14) + (bars ? 13 : 0);
        if (!row.active().isEmpty()) focus(center(max(0, min(n - 1, row.active().getFirst()))), y + h / 2, 5);
        else if (!flags.isEmpty()) focus(flags.getFirst().x, y + h / 2, 2);
        else if (n > 0 && (stack || row.kind() == Kind.RESULT || row.kind() == Kind.PATH))
            focus(center(n - 1), y + h / 2, 1);
    }

    private Token split(String s) {
        if (hash) {
            int split = s.indexOf('=');
            if (split < 0) split = s.indexOf(':');
            if (split >= 0) return new Token(s.substring(0, split), s.substring(split + 1));
        } else if (!pair.isEmpty()) {
            try {
                int idx = Integer.parseInt(s);
                if (idx >= 0 && idx < pair.size()) return new Token(s, pair.get(idx));
            } catch (NumberFormatException ignored) { /* An annotated stack entry isn't an index. */ }
        }
        return new Token(s, null);
    }

    private String pointerName(String name, int index) {
        return index < -1 || index > n ? name + "=" + index : name;
    }

    private boolean below(String name) {
        return name.equals("mid") || jump || row.kind() == Kind.DP
                || name.equals("i") && (row.pointers().containsKey("lt") || row.pointers().containsKey("start"));
    }

    private static boolean isLimit(String name) {
        return name.equals("curEnd") || name.equals("nextEnd") || name.equals("farthest");
    }

    private double center(int i) { return x0 + i * pitch; }
    private double bottom() { return y + h; }

    private String hint() {
        if (jump) return "i 是扫描位置，不代表落脚点";
        if (window) return (search ? "候选 " : "区间 ") + "[" + row.lo() + ", " + row.hi() + ")  ·  " + (row.hi() - row.lo()) + " 项";
        return switch (row.kind()) {
            case STACK -> (pair.isEmpty() ? "" : "下标 / 数值   ·   ") + "栈底  →  栈顶";
            case QUEUE, DEQUE -> "队首  →  队尾";
            case HASH -> row.name().equals("桶首键") ? "桶号 / 首键  ·  教学模型" : "键 / 值  ·  教学模型";
            case DP -> deps.isEmpty() ? "状态表" : "依赖  →  当前状态";
            case PATH -> "路径长度  " + n;
            case RESULT -> n + " 项";
            case HEAP -> "数组表示  ·  " + n + " 项";
            case DISTANCE -> "顶点下标  ·  " + n + " 项";
            default -> n + (row.kind() == Kind.STRING ? " 个字符" : " 个元素");
        };
    }

    @Override void paint(Ink p, Block old, double t) {
        RowBlock prev = (RowBlock) old;
        if (prev != null && t < 1) {
            if (pose == null) pose = new Pose(n, bars);
            pose.rowTop = mix(prev.rowOrigin(), y, t);
            if (bars) pose.zero = mix(prev.bars ? prev.drawnZero() : prev.rowOrigin() + prev.drawnHeight(), base, t);
            pose.cell = mix(prev.drawnCell(), cell, t);
            pose.h = mix(prev.drawnHeight(), h, t);
        } else pose = null;
        p.caption(row.name(), hint(), width, window ? p.mint : p.muted);
        if (jump) {
            if (row.pointers().containsKey("curEnd")) {
                meter(p, prev, t, "curEnd", "当前可达", 39, p.blue);
                meter(p, prev, t, "nextEnd", "下一跳", 67, p.amber);
            } else meter(p, prev, t, "farthest", "最远可达", 39, p.mint);
        }
        if (window) rail(p, prev, t);
        if (bars) p.line(center(0) - cell / 2, drawnZero(), center(n - 1) + cell / 2, drawnZero(), p.line, 1.2);
        if (n == 0 && flags.isEmpty()) {
            p.gc.save();
            if (prev != null && prev.n > 0) p.gc.setGlobalAlpha(clamp(t * 2 - 1, 0, 1));
            p.box(width / 2 - 51, y, 102, h, 5, p.surface, p.line, 1);
            p.center("空", width / 2, y + h / 2, 13, false, p.muted, 80);
            p.gc.restore();
        }
        if (n > 0 && prev != null && prev.n == 0 && prev.flags.isEmpty() && t < .5) {
            p.gc.save(); p.gc.setGlobalAlpha(1 - t * 2);
            p.box(prev.width / 2 - 51, prev.y, 102, prev.h, 5, p.surface, p.line, 1);
            p.center("空", prev.width / 2, prev.y + prev.h / 2, 13, false, p.muted, 80);
            p.gc.restore();
        }
        if (from < 0) ghost(p, -1);
        if (to > n) ghost(p, n);

        Move swap = Move.between(prev == null ? null : prev.row, row);
        int swapA = swap == null ? -1 : swap.a(), swapB = swap == null ? -1 : swap.b();

        Transfer copy = swap == null && prev != null && t < 1 ? Transfer.between(prev.row, row) : null;

        int prefix = 0, diff = prev == null ? 0 : n - prev.n;
        boolean front = diff != 0 && frontChange(prev.row, row);
        if (diff != 0) {
            while (prefix < min(n, prev.n) && row.values().get(prefix).equals(prev.row.values().get(prefix))) prefix++;
            // A common prefix alone cannot distinguish the two ends among duplicate deque entries.
            if (front && (diff < 0 ? row.values().equals(prev.row.values().subList(-diff, prev.n)) :
                    prev.row.values().equals(row.values().subList(diff, n)))) prefix = 0;
            if (diff < 0) {
                p.gc.save();
                for (int i = prefix; i < prefix - diff; ++i) {
                    double x = prev.drawnX(i) + (front ? -18 : 12) * t;
                    if (p.visible(x - prev.cell, 0, prev.cell * 2, prev.height)) {
                        p.gc.setGlobalAlpha((1 - t) * prev.drawnAlpha(i));
                        prev.item(p, i, x, prev.drawnY(i) - 21 * t, null, 1);
                    }
                }
                p.gc.restore();
            }
        }

        if (!deps.isEmpty() && !row.active().isEmpty()) {
            int goal = row.active().getFirst();
            List<Integer> sources = deps.stream().filter(i -> i >= 0 && i < n && i != goal).sorted().toList();
            for (int i = 0; i < sources.size(); i++) {
                int d = sources.get(i);
                double ex = center(goal) + (i - (sources.size() - 1) * .5) * min(16, (cell - 6) / sources.size());
                double top = y - (bars ? 23 : 3) - (window ? 9 : 0);
                if (prev != null && d < prev.n) top = mix(prev.drawnY(d) - (prev.bars ? 23 : 3)
                        - (prev.window ? 9 : 0), top, t);
                p.bridge(center(d), top, ex, top, top - min(compact ? 20 : 28, 8 + abs(goal - d) * 8), p.purple, 1.7);
            }
        }
        for (int i = 0; i < n; i++) {
            boolean visible = p.visible(center(i) - cell, 0, cell * 2, height);
            if (visible && indexed) {
                double at = pose != null && i < prev.n ? mix(prev.center(i), center(i), t) : center(i);
                boolean added = pose != null && i >= prev.n;
                if (added) { p.gc.save(); p.gc.setGlobalAlpha(t); }
                p.value(String.valueOf(i), at, rowOrigin() + drawnHeight() + (bars ? 24 : 15), 13, false, p.dim, cell);
                if (added) p.gc.restore();
            }
            if (i == swapA || i == swapB) continue;
            int source = i;
            if (i >= prefix && diff != 0) source = i < prefix + diff ? -1 : i - diff;
            double x = center(i), yy = y, alpha = 1;
            String before = null;
            if (prev != null) {
                if (source >= 0 && source < prev.n) {
                    x = mix(prev.drawnX(source), x, t); yy = mix(prev.drawnY(source), yy, t);
                    alpha = mix(prev.drawnAlpha(source), 1, t);
                    before = prev.row.values().get(source);
                } else {
                    alpha = t; yy -= 23 * (1 - t);
                    x += (front ? -18 : 12) * (1 - t);
                }
            }
            double arrival = copy != null && i == copy.target() ?
                    (copy.reverse() ? min(1, t * 2) : max(0, 2 * t - 1)) : t;
            if (bars && pose != null) {
                double start = prev.bars && source >= 0 && source < prev.n ? prev.drawnLevel(source) : 0;
                pose.levels[i] = mix(start, level(i), arrival);
            }
            remember(i, x, yy, alpha);
            if (!visible && !p.visible(x - cell, yy - 24, cell * 2, h + 48)) continue;
            if (alpha < 1) { p.gc.save(); p.gc.setGlobalAlpha(alpha); }
            item(p, i, x, yy, before, arrival);
            if (alpha < 1) p.gc.restore();
        }
        for (var flag : flags) pointer(p, prev, t, flag);
        if (swapA >= 0) {
            // Backward playback retraces the same two arcs.
            double arc = sin(t * PI) * min(56, h * .72 + abs(swapA - swapB) * 2);
            if (swap.reverse()) arc = -arc;
            swapItem(p, prev, swapA, swapB, -arc, t);
            if (swapA != swapB) swapItem(p, prev, swapB, swapA, arc, t);
        }
        if (copy != null && t > 0) transfer(p, prev, copy, t);
    }

    private void transfer(Ink p, RowBlock prev, Transfer copy, double t) {
        int a = copy.reverse() ? copy.target() : copy.source();
        int b = copy.reverse() ? copy.source() : copy.target();
        String value = prev.row.values().get(a);
        double x = mix(prev.drawnX(a), center(b), t);
        double y1 = prev.bars ? prev.drawnZero() - prev.drawnLevel(a) : prev.drawnY(a) + prev.drawnHeight() / 2;
        double y2 = bars ? base - level(b) : y + h / 2;
        double cy = mix(y1, y2, t) - sin(t * PI) * (bars ? 28 : min(42, h * .7 + 4));
        double w = min(drawnCell(), max(24, Ink.tokenWidth(value) + 18));
        p.gc.save();
        p.gc.setGlobalAlpha(min(1, 4 * min(t, 1 - t)));
        p.box(x - w / 2, cy - 13, w, 26, 6, p.raised, p.purple, 1.8);
        p.value(value, x, cy, 16, true, p.text, w - 4);
        p.gc.restore();
    }

    private void swapItem(Ink p, RowBlock prev, int index, int source, double arc, double t) {
        double x = mix(prev.drawnX(source), center(index), t);
        double left = abs(center(index) - prev.drawnX(source));
        double fraction = clamp(left / max(1, abs(center(index) - prev.center(source))), 0, 1);
        double yy = mix(prev.drawnY(source), y, t) + arc * fraction;
        double alpha = mix(prev.drawnAlpha(source), 1, t);
        remember(index, x, yy, alpha);
        if (bars && pose != null) pose.levels[index] = mix(prev.bars ? prev.drawnLevel(source) : 0, level(index), t);
        if (alpha < 1) { p.gc.save(); p.gc.setGlobalAlpha(alpha); }
        item(p, index, x, yy, null, t);
        if (alpha < 1) p.gc.restore();
    }

    private void ghost(Ink p, int i) {
        p.gc.save(); p.gc.setLineDashes(4, 4);
        p.box(center(i) - cell / 2, y, cell, h, 5, p.bg, p.line, 1.2);
        p.gc.restore();
        p.center("界", center(i), y + h / 2, 13, false, p.muted, cell - 4);
        p.value(i == n ? (cell < 33 ? String.valueOf(n) : "n=" + n) : "-1", center(i), bottom() + (bars ? 24 : 15), 13, false, p.muted, cell + 3);
    }

    private void item(Ink p, int i, double x, double yy, String before, double t) {
        double cell = drawnCell(), h = drawnHeight();
        boolean hot = active.contains(i), dep = deps.contains(i), finished = done.contains(i);
        boolean excluded = window && (i < row.lo() || i >= row.hi());
        boolean reachable = jump && i <= row.pointers().getOrDefault("curEnd", row.pointers().getOrDefault("farthest", -1));
        boolean candidate = jump && !reachable && i <= row.pointers().getOrDefault("nextEnd", -1);
        Color accent = hot ? (jump ? p.mint : p.amber) : dep ? p.purple : reachable && row.pointers().containsKey("curEnd")
                ? p.blue : finished || reachable ? p.mint : candidate ? p.amber :
                window && !excluded ? p.mint : excluded ? p.faint : stack && i == n - 1 ? p.blue : p.line;
        Color fill = excluded && !hot ? p.bg : p.surface.interpolate(accent, hot ? .22 : .12);
        Color fg = hot || dep || finished ? accent : excluded ? p.dim : p.text;
        double lw = hot ? 2 : 1.15;
        String value = row.values().get(i);
        if (bars) {
            double v = drawnLevel(i), bh = max(2, abs(v));
            double by = drawnZero() + (yy - rowOrigin()) - (v >= 0 ? bh : 0);
            var c = accent == p.line ? p.blue : accent;
            boolean blank = Double.isNaN(heights[i]);
            if (blank && (before == null || t > .85) || ("·".equals(before) || "—".equals(before)) && t == 0) {
                p.gc.save(); p.gc.setLineDashes(4, 4);
                p.box(x - cell / 2, drawnZero() - 15, cell, 16, 3, p.bg, accent, 1.2);
                p.gc.restore();
            } else p.box(x - cell / 2, by, cell, bh, 3, p.surface.interpolate(c, .62), c, lw);
            String s = before != null && t < .5 ? before : value;
            if (!(s.equals("·") || s.equals("—")))
                p.value(s, x, by + (v >= 0 ? -11 : bh + 11), 14, true, fg, cell + 4);
            return;
        }
        p.box(x - cell / 2, yy, cell, h, 5, fill, accent, lw);
        if (tokens != null && tokens[i].extra() != null) {
            Token token = tokens[i];
            Token old = hash && before != null && !before.equals(value) ? split(before) : null;
            p.update(token.value(), old == null ? null : old.value(), x, yy + h * .27,
                    13, false, p.muted, cell - 5, 5, t);
            p.update(token.extra(), old == null ? null : old.extra(), x, yy + h * .71,
                    16, true, fg, cell - 5, 6, t);
        } else {
            int size = solo ? 20 : compact ? 16 : 18;
            p.update(value, before, x, yy + h / 2, size, true, fg, cell - 5, 10, t);
        }
    }

    private void meter(Ink p, RowBlock prev, double t, String key, String title, double top, Color color) {
        Integer end = row.pointers().get(key);
        if (end == null || n == 0) return;
        double limit = end;
        if (prev != null) limit = mix(prev.row.pointers().getOrDefault(key, end), end, t);
        double l = center(0) - cell / 2;
        double r = center(n - 1) + cell / 2;
        double v = clamp(center(0) + limit * pitch + cell / 2, l, r);
        double textX = max(l, p.left + 14);
        p.start(title + "   " + key + " = " + end, textX, top, 12, false, color, min(max(200, r - l), p.right - 10 - textX));
        p.box(l, top + 11, r - l, 3, 1.5, p.faint, null, 0);
        p.box(l, top + 11, v - l, 3, 1.5, color, null, 0);
        p.dot(v, top + 12.5, 3.5, color);
    }

    private void rail(Ink p, RowBlock prev, double t) {
        double l = center(row.lo()) - pitch / 2, r = center(row.hi()) - pitch / 2;
        if (prev != null && prev.window) {
            l = mix(prev.center(prev.row.lo()) - prev.pitch / 2, l, t);
            r = mix(prev.center(prev.row.hi()) - prev.pitch / 2, r, t);
        }
        double ty = rowOrigin() - (bars ? 25 : 9);
        p.gc.save();
        if (pose != null && !prev.window) p.gc.setGlobalAlpha(t);
        p.line(l, ty, r, ty, p.mint, 1.65);
        p.line(l, ty, l, ty + 5, p.mint, 1.65);
        p.dot(r, ty, 3.5, p.mint); p.dot(r, ty, 2, p.bg);
        p.gc.restore();
    }

    private double anchor(Flag f) {
        return f.side < 0 ? y - (window ? 15 : 4) - (bars ? 21 : 0) - dependency : bottom() + (indexed ? 26 : 4) + (bars ? 12 : 0);
    }

    private void pointer(Ink p, RowBlock prev, double t, Flag f) {
        double x = f.x, anchor = anchor(f), label = anchor + f.side * (22 + f.y * 18);
        boolean added = pose != null;
        if (prev != null) for (var old : prev.flags) if (old.key.equals(f.key)) {
            added = false;
            CursorPose drawn = prev.pose == null ? null : prev.pose.pointers.get(old.key);
            double fromAnchor = drawn == null ? prev.anchor(old) : drawn.anchor;
            double fromLabel = drawn == null ? fromAnchor + old.side * (22 + old.y * 18) : drawn.label;
            x = mix(drawn == null ? old.x : drawn.x, x, t);
            anchor = mix(fromAnchor, anchor, t);
            label = mix(fromLabel, label, t);
        }
        if (added) {
            double dy = rowOrigin() - y;
            anchor += dy;
            label += dy;
            p.gc.save(); p.gc.setGlobalAlpha(t);
        }
        if (pose != null) pose.pointers.put(f.key, new CursorPose(x, anchor, label));
        Color c = jump ? p.mint : p.pointer(f.key, f.color);
        String name = pointerName(f.key, f.at);
        double span = min(105, Ink.length(name, 13, true) + 5);
        double tx = clamp(x, span / 2, width - span / 2);
        p.arrow(x, anchor + f.side * 11, x, anchor, c, 1.6, 6);
        p.center(name, tx, label, 13, true, c, span);
        if (added) p.gc.restore();
    }

    @Override Hit hit(double px, double py) {
        if (py < y || py > bottom() + 20) return null;
        int i = (int) round((px - x0) / pitch);
        if (i >= 0 && i < n) {
            String info = row.name() + "[" + i + "] = " + Ink.readable(row.values().get(i));
            if (stack && i == n - 1) info += "  ·  栈顶";
            if (!pair.isEmpty() && tokens[i].extra() != null) info += "  ·  对应值 " + Ink.readable(tokens[i].extra());
            return new Hit(info);
        }
        if (i == n && to > n) return new Hit("下标 " + n + " 是数组右侧边界，不可读取。");
        if (i == -1 && from < 0) return new Hit("下标 -1 是数组左侧边界，不可读取。");
        return null;
    }
}
