package cn.algostudio.debugger;

import javafx.animation.AnimationTimer;
import javafx.geometry.BoundingBox;
import javafx.geometry.Bounds;
import javafx.scene.layout.Region;
import javafx.scene.shape.Rectangle;
import org.fxmisc.richtext.CodeArea;

/**
 * Move just the execution background. The text, selection, breakpoints and the
 * logical active line are owned by RichTextFX and never travel with this node.
 * Coordinates are local to the code viewport, including when the find bar is open.
 */
final class ExecutionSlide extends AnimationTimer {
    private final CodeArea area;
    private final Runnable park;
    private final Region band = new Region();
    private final Rectangle clip = new Rectangle();
    private int source, target, waits;
    private long startNanos;
    private double fromTop, fromHeight, progress, durationNanos;
    private boolean locating;

    ExecutionSlide(CodeArea area, Region palette, Runnable park) {
        this.area = area;
        this.park = park;
        band.getStyleClass().add("j-execution-slide");
        band.setManaged(false);
        band.setMouseTransparent(true);
        band.setVisible(false);
        band.setClip(clip);
        band.backgroundProperty().bind(palette.backgroundProperty());
    }

    Region node() { return band; }
    boolean moving() { return band.isVisible(); }

    // A normal step should be easy to follow. Keep some dwell time even at 8x.
    static double durationMillis(int distance, double stepMillis) {
        double base = 180 + Math.min(68, 17 * Math.sqrt(Math.max(0, distance - 1)));
        double factor = Math.clamp(Math.pow(stepMillis / 1050.0, .22), .66, 1.32);
        return Math.min(stepMillis * .65, base * factor);
    }

    Bounds current(int line) {
        return moving() ? new BoundingBox(0, band.getLayoutY(), band.getWidth(), band.getHeight()) : row(line);
    }

    void move(int previous, int next, double stepMillis) {
        if (previous <= 0 || next <= 0 || area.getScene() == null || area.isPressed()
                || area.getWidth() < 20 || area.getHeight() < 8 || !(stepMillis > 0)) {
            finish();
            return;
        }
        // A rapid key press retargets the visible band, never a queue of transitions.
        Bounds old = current(previous);
        if (old != null) begin(old, moving() ? 0 : previous, next, Math.abs(next-previous), stepMillis);
    }

    // Another listing can use different line numbers, fonts and wrapped heights.
    // Carry coordinates only; never retain the old editor or a recycled row.
    void inherit(Bounds old, int next, double stepMillis) {
        if (next > 0 && old.getHeight() > 0 && stepMillis > 0 && !area.isPressed()) {
            begin(old, 0, next, 3, stepMillis);
            area.requestLayout();
        }
    }

    private void begin(Bounds old, int previous, int next, int distance, double stepMillis) {
        fromTop = old.getMinY();
        fromHeight = old.getHeight();
        source = previous;
        target = next;
        durationNanos = durationMillis(distance, stepMillis) * 1_000_000d;
        startNanos = 0;
        progress = 0;
        waits = 0;
        locating = true;
        place(fromTop, fromHeight);
        if (!moving()) {
            band.setVisible(true);
            start();
        }
    }

    // A visibility query also resolves pending Flowless placement before measuring the row.
    Bounds row(int line) {
        int index = line - 1;
        if (index < 0 || index >= area.getParagraphs().size()
                || area.allParToVisibleParIndex(index).isEmpty()) return null;
        var number = area.getParagraphGraphic(index);
        var box = number == null ? null : number.getParent();
        if (box == null || box.getScene() != area.getScene()) return null;
        Bounds b = area.sceneToLocal(box.localToScene(box.getLayoutBounds()));
        return b == null || b.getHeight() <= 0 ? null : b;
    }

    /**
     * A page change near the end of a file can place a different statement at
     * exactly the old screen coordinates. Leave up to one row of travel in
     * reading order without shifting the starting frame or clipping the target.
     */
    boolean separateLanding() {
        if (!moving() || !locating || source == 0 || source == target) return false;
        var dest = row(target);
        if (dest == null || Math.abs(dest.getMinY() - fromTop) >= 1
                || Math.abs(dest.getHeight() - fromHeight) >= 1) return false;
        double room = target > source ? area.getHeight() - dest.getMaxY() : dest.getMinY();
        double travel = Math.min(Math.min(32, dest.getHeight()), Math.floor(room) - 1);
        if (travel < 8) return false;
        area.scrollYBy(target > source ? -travel : travel);
        return true;
    }

    // Called after virtual rows have been laid out or scrolled into view.
    void layout() {
        if (!moving()) return;
        var dest = row(target);
        if (dest == null) return;
        if (locating) {
            if (source != 0 && row(source) == null && Math.abs(fromTop - dest.getMinY()) < 1) {
                // Two distant statements can both be centered by virtualization.
                fromHeight = Math.min(fromHeight, area.getHeight() / 2);
                fromTop = target > source ? 0 : area.getHeight() - fromHeight;
            }
            // A narrower editor can have a much shorter viewport than the old listing.
            fromTop = Math.clamp(fromTop, Math.min(0, -fromHeight + 8), Math.max(0, area.getHeight() - 8));
            locating = false;
        }
        // Keep the starting position in viewport coordinates. Scrolling the page
        // near an edge or reflowing a different language can move the target;
        // moving both ends would first push the frame in the opposite direction.
        double eased = progress * progress * (3 - 2 * progress);
        place(fromTop + (dest.getMinY() - fromTop) * eased,
                fromHeight + (dest.getHeight() - fromHeight) * eased);
    }

    private void place(double top, double height) {
        band.resizeRelocate(0, top, area.getWidth(), height);
        clip.setY(-top);
        clip.setWidth(area.getWidth());
        clip.setHeight(area.getHeight());
    }

    @Override public void handle(long now) {
        if (area.getScene() == null || !area.isVisible()) { finish(); return; }
        if (locating) {
            if (++waits > 3) finish();
            return;
        }
        if (startNanos == 0) startNanos = now - 8_000_000L;
        progress = Math.clamp((now - startNanos) / durationNanos, 0, 1);
        if (progress == 1) finish();
        else layout();
    }

    void finish() {
        if (!moving()) return;
        stop();
        band.setVisible(false);
        locating = false;
        park.run();
    }
}
