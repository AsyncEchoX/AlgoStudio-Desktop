package cn.algostudio.renderer;

import javafx.scene.paint.Color;
import static java.lang.Math.*;

/** One geometry for painting and hit-testing. The bridge has a short rounded bend at each corner. */
record Wire(Mode mode, double x0, double y0, double x1, double y1, double cx, double cy,
            double labelX, double labelY, double shiftX, double shiftY) {
    enum Mode { LINE, CURVE, BRIDGE }

    void draw(Ink p, boolean directed, Color color, double thickness) {
        switch (mode) {
            case BRIDGE -> p.bridge(x0, y0, x1, y1, cy, color, thickness, directed);
            case CURVE -> {
                p.gc.setStroke(color); p.gc.setLineWidth(thickness);
                p.gc.beginPath(); p.gc.moveTo(x0, y0); p.gc.quadraticCurveTo(cx, cy, x1, y1); p.gc.stroke();
                if (directed) p.head(x1, y1, x1 - cx, y1 - cy, color, 7);
            }
            case LINE -> {
                if (directed) p.arrow(x0, y0, x1, y1, color, thickness, 7);
                else p.line(x0, y0, x1, y1, color, thickness);
            }
        }
    }

    private static double distance(double ax, double ay, double bx, double by, double x, double y) {
        double dx = bx - ax, dy = by - ay;
        double t = Block.clamp(((x - ax) * dx + (y - ay) * dy) / max(.000001, dx * dx + dy * dy), 0, 1);
        return hypot(x - ax - t * dx, y - ay - t * dy);
    }

    double distance(double x, double y) {
        if (mode == Mode.LINE) return distance(x0, y0, x1, y1, x, y);
        if (mode == Mode.BRIDGE)
            return min(distance(x0, cy, x1, cy, x, y),
                    min(distance(x0, y0, x0, cy, x, y), distance(x1, y1, x1, cy, x, y)));
        double best = Double.POSITIVE_INFINITY, px = x0, py = y0;
        for (int i = 1; i <= 20; i++) {
            double t = i * .05, s = 1 - t;
            double nx = s * s * x0 + 2 * s * t * cx + t * t * x1;
            double ny = s * s * y0 + 2 * s * t * cy + t * t * y1;
            best = min(best, distance(px, py, nx, ny, x, y));
            px = nx; py = ny;
        }
        return best;
    }
}
