package cn.algostudio.renderer;

import cn.algostudio.core.Board.Mark;
import javafx.geometry.VPos;
import javafx.scene.canvas.GraphicsContext;
import javafx.scene.paint.Color;
import javafx.scene.shape.StrokeLineCap;
import javafx.scene.shape.StrokeLineJoin;
import javafx.scene.text.*;

import java.util.*;

import static java.lang.Math.*;

/** Canvas primitives in logical units. The palette never depends on the system theme. */
final class Ink {
    final GraphicsContext gc;
    final Color bg, dot, surface, raised, line, faint, text, muted, dim, mint, blue, amber, red, purple;
    double left, top, right, bottom;

    Ink(GraphicsContext gc, boolean light) { this(gc, light, false); }

    Ink(GraphicsContext gc, boolean light, boolean beige) {
        this.gc = gc;
        bg = beige ? Color.web("#fbf5e7") : color(light, "#191f2a", "#ffffff");
        dot = beige ? Color.web("#e8dcc1") : color(light, "#2b3647", "#e3ebf6");
        surface = beige ? Color.web("#fffaf0") : color(light, "#212b3a", "#f7f9fc");
        raised = beige ? Color.web("#f2e8d0") : color(light, "#2a394e", "#e9f0f9");
        line = beige ? Color.web("#c3b493") : color(light, "#4a5d77", "#afc1d6");
        faint = beige ? Color.web("#e3d8bb") : color(light, "#344257", "#d9e2f0");
        text = beige ? Color.web("#392d20") : color(light, "#e7eef9", "#192b42");
        muted = beige ? Color.web("#67563e") : color(light, "#b5c6db", "#445e7b");
        dim = beige ? Color.web("#796345") : color(light, "#96adc9", "#5b708a");
        mint = beige ? Color.web("#066c55") : color(light, "#42d3b1", "#007a63");
        blue = beige ? Color.web("#315c9a") : color(light, "#79adff", "#1a61b2");
        amber = beige ? Color.web("#955000") : color(light, "#f5bc61", "#a35504");
        red = beige ? Color.web("#ad3449") : color(light, "#ff8594", "#bd3756");
        purple = beige ? Color.web("#734695") : color(light, "#b7a2ff", "#6746c6");
        gc.setTextBaseline(VPos.CENTER);
        gc.setLineCap(StrokeLineCap.ROUND);
        gc.setLineJoin(StrokeLineJoin.ROUND);
    }

    private static Color color(boolean light, String dark, String bright) {
        return Color.web(light ? bright : dark);
    }

    boolean visible(double x, double y, double w, double h) {
        return x + w >= left && y + h >= top && x <= right && y <= bottom;
    }

    Color mark(Mark m) {
        return switch (m) {
            case ACTIVE -> amber;
            case DONE -> mint;
            case PATH -> blue;
            case FOCUS -> purple;
            case MUTED -> dim;
            case RED -> red;
            case BLACK -> Color.web("#101622");
            default -> line;
        };
    }

    Color pointer(String key, int index) {
        return switch (key) {
            case "left", "l", "lt", "slow", "prev", "curEnd", "farthest" -> mint;
            case "right", "r", "gt", "fast", "next", "nextEnd" -> red;
            case "mid", "m", "cur", "pivot" -> amber;
            case "i", "head", "start" -> blue;
            case "j", "end" -> purple;
            default -> switch (index % 5) {
                case 1 -> amber;
                case 2 -> purple;
                case 3 -> mint;
                case 4 -> red;
                default -> blue;
            };
        };
    }

    void box(double x, double y, double w, double h, double radius, Color fill, Color border, double lw) {
        if (w <= 0 || h <= 0) return;
        if (fill != null) {
            gc.setFill(fill); gc.fillRoundRect(x, y, w, h, radius * 2, radius * 2);
        }
        if (border != null && lw > 0) {
            gc.setLineWidth(lw); gc.setStroke(border); gc.strokeRoundRect(x, y, w, h, radius * 2, radius * 2);
        }
    }

    void dot(double x, double y, double r, Color c) {
        gc.setFill(c); gc.fillOval(x - r, y - r, r * 2, r * 2);
    }

    void line(double x, double y, double x2, double y2, Color c, double lw) {
        gc.setStroke(c); gc.setLineWidth(lw); gc.strokeLine(x, y, x2, y2);
    }

    void head(double x, double y, double dx, double dy, Color c, double size) {
        double len = hypot(dx, dy);
        if (len < .001) return;
        double ux = size * dx / len, uy = size * dy / len;
        gc.setFill(c);
        gc.fillPolygon(new double[]{x, x - ux + uy * .5, x - ux - uy * .5},
                new double[]{y, y - uy - ux * .5, y - uy + ux * .5}, 3);
    }

    void arrow(double x, double y, double x2, double y2, Color c, double lw, double size) {
        double dx = x2 - x, dy = y2 - y, len = hypot(dx, dy);
        if (len < 1) return;
        line(x, y, x2 - size * .35 * dx / len, y2 - size * .35 * dy / len, c, lw);
        head(x2, y2, dx, dy, c, size);
    }

    /** A rounded rectangular link with the start and arrowhead at opposite ends. */
    void bridge(double x, double y, double ex, double ey, double over, Color c, double lw) {
        bridge(x, y, ex, ey, over, c, lw, true);
    }

    void bridge(double x, double y, double ex, double ey, double over, Color c, double lw, boolean directed) {
        double r = min(9, min(abs(ex - x) / 3, min(abs(over - y), abs(over - ey)) * .5));
        double rx = copySign(r, ex - x), ry = copySign(r, over - y);
        gc.setStroke(c); gc.setLineWidth(lw);
        gc.beginPath(); gc.moveTo(x, y); gc.lineTo(x, over - ry);
        gc.quadraticCurveTo(x, over, x + rx, over);
        gc.lineTo(ex - rx, over); gc.quadraticCurveTo(ex, over, ex, over - ry);
        gc.lineTo(ex, directed ? ey + copySign(2, ry) : ey); gc.stroke();
        if (directed) head(ex, ey, 0, -ry, c, 6);
    }

    private static final String UI = choose("Microsoft YaHei UI", "Microsoft YaHei", "Noto Sans CJK SC", "System");
    private static final String MONO = choose("JetBrains Mono", "Consolas", "Cascadia Mono", "Monospaced");
    private static final Map<Integer,Font> fonts = new HashMap<>();
    private static final Map<Measure,Double> measured = new LinkedHashMap<>(320, .75f, true) {
        @Override protected boolean removeEldestEntry(Map.Entry<Measure,Double> e) { return size() > 4096; }
    };
    private record Measure(Font font, String text) {}
    private static final Text probe = new Text();

    private static String choose(String... options) {
        var all = Font.getFamilies();
        for (String family : options) if (all.contains(family)) return family;
        return options[options.length - 1];
    }

    private static Font font(int size, boolean bold, boolean number) {
        int key = size * 4 + (bold ? 1 : 0) + (number ? 2 : 0);
        return fonts.computeIfAbsent(key,
                k -> Font.font(number ? MONO : UI, bold ? FontWeight.BOLD : FontWeight.NORMAL, size));
    }

    private static double width(String text, Font font) {
        return measured.computeIfAbsent(new Measure(font, text), k -> {
            probe.setFont(k.font()); probe.setText(k.text());
            return ceil(probe.getLayoutBounds().getWidth());
        });
    }

    static double length(String value, int size, boolean bold) {
        return width(value, font(size, bold, false));
    }

    /** Same font as value(), including the monospace fallback. Avoid measuring giant debug values. */
    static double valueWidth(String value, int size, boolean bold, double ceiling) {
        if (value != null && value.length() > 80) return ceiling;
        String s = readable(value);
        return min(ceiling, width(s, font(size, bold, s.chars().allMatch(ch -> ch < 127))));
    }

    /** Enough space for all digits of a signed long at 12 px. Longer labels retain a tooltip. */
    static double tokenWidth(String s) {
        if (s != null && s.length() <= 20 && s.chars().allMatch(ch -> ch >= 32 && ch < 127)) {
            return s.length() * DIGIT;
        }
        return valueWidth(s, 12, true, 150);
    }

    private static final double DIGIT = width("1234567890", font(12, true, true)) / 10;

    static String readable(String s) {
        if (s == null) return "null";
        if (s.isEmpty()) return "\"\"";
        if (s.equals(" ")) return "␣";
        return s.replace("\n", "\\n").replace("\r", "\\r").replace("\t", "\\t");
    }

    private static String trim(String s, Font font, double limit) {
        if (s.length() <= 80 && width(s, font) <= limit + .5) return s;
        int lo = 0, hi = min(s.length(), 80);
        while (lo < hi) {
            int mid = (lo + hi + 1) >>> 1;
            if (width(s.substring(0, mid) + "…", font) > limit) hi = mid - 1;
            else lo = mid;
        }
        if (lo != 0 && Character.isHighSurrogate(s.charAt(lo - 1))) lo--;
        return s.substring(0, lo) + "…";
    }

    private void label(String s, double x, double y, Font f, Color color, TextAlignment align, double max) {
        if (max < 5 || s == null || s.isBlank()) return;
        gc.setFill(color); gc.setTextAlign(align); gc.setFont(f);
        gc.fillText(trim(s, f, max), x, y);
    }

    void center(String s, double x, double y, int size, boolean bold, Color color, double max) {
        label(s, x, y, font(size, bold, false), color, TextAlignment.CENTER, max);
    }

    void start(String s, double x, double y, int size, boolean bold, Color color, double max) {
        label(s, x, y, font(size, bold, false), color, TextAlignment.LEFT, max);
    }

    void end(String s, double x, double y, int size, boolean bold, Color color, double max) {
        label(s, x, y, font(size, bold, false), color, TextAlignment.RIGHT, max);
    }

    void value(String s, double x, double y, int size, boolean bold, Color c, double maxWidth) {
        s = readable(s);
        boolean number = s.chars().allMatch(ch -> ch < 127);
        Font f = font(size, bold, number);
        while (size > 12 && (s.length() > 80 || width(s, f) > maxWidth)) f = font(--size, bold, number);
        label(s, x, y, f, c, TextAlignment.CENTER, maxWidth);
    }

    /** A write changes one value in an existing cell. Keep the frame and any row/column keys still. */
    void update(String value, String before, double x, double y, int size, boolean bold, Color color,
                double maxWidth, double travel, double t) {
        if (before == null || before.equals(value) || t >= 1) {
            value(value, x, y, size, bold, color, maxWidth);
            return;
        }
        double alpha = gc.getGlobalAlpha();
        gc.save();
        gc.setGlobalAlpha(alpha * max(0, 1 - t * 1.8));
        value(before, x, y - travel * t, size, bold, color, maxWidth);
        gc.setGlobalAlpha(alpha * max(0, t * 1.8 - .8));
        value(value, x, y + travel * (1 - t), size, bold, color, maxWidth);
        gc.restore();
    }

    void caption(String title, String hint, double width, Color accent) {
        double l = max(2, left + 14), r = min(width - 2, right - 14);
        double available = max(0, r - l);
        double hintWidth = min(available * .61, length(hint, 12, false));
        double titleWidth = min(max(0, available - hintWidth - 12), length(title, 14, true));
        start(title, l, 10, 14, true, text, titleWidth);
        if (r - hintWidth - l - titleWidth > 32)
            line(l + titleWidth + 12, 11, r - hintWidth - 12, 11, faint, 1);
        end(hint, r, 10, 12, false, accent, hintWidth + 1);
    }
}
