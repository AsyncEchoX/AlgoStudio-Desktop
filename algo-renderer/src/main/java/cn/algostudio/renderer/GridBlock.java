package cn.algostudio.renderer;

import cn.algostudio.core.Board.Grid;
import javafx.scene.paint.Color;
import java.util.*;

import static java.lang.Math.*;

/** Logical dependencies are stored as row-major cell indices, not inferred from the formula's text. */
final class GridBlock extends Block {
    private final Grid grid;
    private final Set<Integer> deps, path;
    private final double sx, sy, ox, oy, rowWidth;
    private double headerX, headerY;
    private final List<String> labels;

    GridBlock(String key, Grid grid, double w, boolean compact) { this(key, grid, w, compact, List.of()); }

    GridBlock(String key, Grid grid, double w, boolean compact, List<String> labels) {
        super(key, w);
        this.grid = grid; this.labels = labels;
        deps = new HashSet<>(grid.deps()); path = new HashSet<>(grid.path());
        int count = max(1, grid.cols());
        double token = Ink.tokenWidth(String.valueOf(count - 1));
        for (var value : grid.values()) token = max(token, Ink.tokenWidth(value));
        double labelSize = Ink.tokenWidth(String.valueOf(max(0, grid.rows() - 1)));
        for (var label : labels) labelSize = max(labelSize, Ink.tokenWidth(label));
        rowWidth = max(28, labelSize + 8);
        double minStep = max(30, max(token + (token > 60 ? 18 : 12), labels.isEmpty() ? 0 : rowWidth));
        sx = clamp((w - rowWidth - 12) / count, minStep, max(minStep, compact ? 42 : 52));
        sy = min(sx, compact ? 32 : 40);
        width = max(w, rowWidth + 12 + count * sx);
        ox = (width - count * sx + rowWidth) / 2 + sx / 2;
        oy = 49 + sy / 2;
        headerX = ox - sx / 2 - rowWidth / 2 - 2; headerY = 36;
        height = 50 + sy * max(1, grid.rows());
        if (valid(grid.current())) focus(x(grid.current()), y(grid.current()), 8);
    }

    private boolean valid(int i) { return i >= 0 && i < grid.values().size(); }
    private double x(int i) { return ox + (i % grid.cols()) * sx; }
    private double y(int i) { return oy + (i / grid.cols()) * sy; }
    private String label(int i) { return labels.isEmpty() ? String.valueOf(i) : labels.get(i); }

    @Override void paint(Ink p, Block old, double t) {
        GridBlock prev = (GridBlock) old;
        int rows = grid.rows(), cols = grid.cols(), current = grid.current();
        String hint = !deps.isEmpty() ? "依赖  →  当前" : path.isEmpty() ? "" : "路径";
        p.caption(grid.name(), hint + "    " + rows + " × " + cols, width, p.muted);
        if (rows == 0 || cols == 0) {
            p.center("空表", width / 2, oy, 14, false, p.muted, width); return;
        }
        int i0 = max(0, (int)floor((p.top - oy) / sy)), i1 = min(rows - 1, (int)ceil((p.bottom - oy) / sy));
        int j0 = max(0, (int)floor((p.left - ox) / sx)), j1 = min(cols - 1, (int)ceil((p.right - ox) / sx));
        for (int i = i0; i <= i1; ++i) {
            for (int j = j0; j <= j1; ++j) {
                int index = i * cols + j;
                double cx = x(index), cy = y(index);
                boolean hot = index == current, dep = deps.contains(index), trail = path.contains(index);
                Color edge = hot ? p.amber : dep ? p.purple : trail ? p.mint : p.line;
                String value = grid.values().get(index);
                boolean blank = value.isBlank() || value.equals("·") || value.equals("—");
                Color bg = hot || dep || trail ? p.surface.interpolate(edge, .16) : blank ? p.bg : p.surface;
                p.box(cx - sx / 2 + 2, cy - sy / 2 + 2, sx - 4, sy - 4, 4, bg,
                        blank && !hot && !dep && !trail ? p.faint : edge, hot ? 2 : 1.1);
                boolean changed = prev != null && prev.valid(index) && !prev.grid.values().get(index).equals(value);
                if (changed) {
                    p.gc.save(); p.gc.setGlobalAlpha(1 - t);
                    p.value(prev.grid.values().get(index), cx, cy - t * 10, 14, false, p.dim, sx - 6);
                    p.gc.setGlobalAlpha(t);
                }
                p.value(value, cx, cy + (changed ? (1 - t) * 10 : 0), 15, hot || dep,
                        hot || dep || trail ? edge : blank ? p.dim : p.text, sx - 7);
                if (changed) p.gc.restore();
            }
        }
        if (valid(current)) for (int d : deps) if (valid(d)) connect(p, d, current, p.purple);
        if (labels.isEmpty()) for (int i = 1; i < grid.path().size(); i++) {
            int a = grid.path().get(i - 1), b = grid.path().get(i);
            if (valid(a) && valid(b)) connect(p, a, b, p.mint);
        }
        // Keep both coordinates visible at deep cells of a large DP or adjacency matrix.
        double x = ox - sx / 2 - rowWidth / 2 - 2;
        headerX = max(x, p.left + rowWidth / 2 + 6);
        headerY = max(36, p.top + 14);
        if (headerY > 36) p.box(p.left, p.top, p.right - p.left, 26, 0, p.bg, null, 0);
        if (headerX > x) p.box(p.left, headerY - 10, rowWidth + 8, p.bottom - headerY + 10, 0, p.bg, null, 0);
        for (int j = j0; j <= j1; ++j) if (ox + j * sx > headerX + rowWidth / 2)
            p.value(label(j), ox + j * sx, headerY, 13, false,
                    valid(current) && current % cols == j ? p.amber : p.dim, sx - 2);
        for (int i = i0; i <= i1; ++i) if (oy + i * sy > headerY + 12)
            p.value(label(i), headerX, oy + i * sy, 13, false,
                    valid(current) && current / cols == i ? p.amber : p.dim, rowWidth - 3);
    }

    private void connect(Ink p, int a, int b, Color c) {
        if (a == b) return;
        double x0 = x(a), y0 = y(a), x1 = x(b), y1 = y(b);
        double dx = x1 - x0, dy = y1 - y0;
        if (!p.visible(min(x0, x1) - sx, min(y0, y1) - sy, abs(dx) + sx * 2, abs(dy) + sy * 2)) return;
        double scale = 1 / max(abs(dx) / (sx * .5 - 5), abs(dy) / (sy * .5 - 5));
        if (dy == 0 && abs(dx) > sx + 1) {
            p.bridge(x0, y0 - sy * .36, x1, y1 - sy * .36, y0 - sy * .52, c, 1.8);
        } else if (dx == 0 && abs(dy) > sy + 1) {
            p.gc.save(); p.gc.rotate(90);
            p.bridge(y0, -x0 + sx * .39, y1, -x1 + sx * .39, -x0 + sx * .52, c, 1.8);
            p.gc.restore();
        } else {
            p.arrow(x0 + scale * dx, y0 + scale * dy, x1 - scale * dx, y1 - scale * dy, c, 1.9, 6.5);
        }
    }

    @Override Hit hit(double px, double py) {
        if (px <= headerX + rowWidth / 2 || py <= headerY + 12) return null;
        int col = (int)round((px - ox) / sx), row = (int)round((py - oy) / sy);
        if (col < 0 || col >= grid.cols() || row < 0 || row >= grid.rows()) return null;
        return new Hit(grid.name() + "[" + label(row) + "][" + label(col) + "] = " +
                Ink.readable(grid.values().get(row * grid.cols() + col)));
    }
}
