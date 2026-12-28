package cn.algostudio.renderer;

import cn.algostudio.core.Board;
import javafx.animation.AnimationTimer;
import javafx.beans.value.ChangeListener;
import javafx.beans.value.WeakChangeListener;
import javafx.collections.ListChangeListener;
import javafx.collections.WeakListChangeListener;
import javafx.geometry.Point2D;
import javafx.scene.AccessibleRole;
import javafx.scene.Cursor;
import javafx.scene.Parent;
import javafx.scene.canvas.Canvas;
import javafx.scene.control.ContextMenu;
import javafx.scene.control.MenuItem;
import javafx.scene.control.Tooltip;
import javafx.scene.input.Clipboard;
import javafx.scene.input.ClipboardContent;
import javafx.scene.input.MouseButton;
import javafx.scene.layout.Region;
import javafx.util.Duration;

import java.util.Objects;
import java.util.function.Consumer;

import static cn.algostudio.renderer.Block.*;
import static java.lang.Math.*;
import static cn.algostudio.renderer.Block.clamp;

/**
 * Model-driven, focusable viewport. The single timer only interpolates geometry.
 * Playback order and the historical state belong to the engine.
 */
public final class VisualBoard extends Region {
    /** The original Network.name and vertex ids. A null toId denotes a vertex, otherwise an edge. */
    public record Selection(String network, int nodeId, Integer toId, String label) {}
    private Consumer<Selection> onSelection;

    private final Canvas canvas = new Canvas();
    private final Settings settings = new Settings();
    private final Tooltip tooltip = new Tooltip();
    private ContextMenu copyPopup;
    private Board board = Board.EMPTY;
    private Plan current, previous;
    private Ink ink = new Ink(canvas.getGraphicsContext2D(), false);
    private boolean reduced, light, beige, manual, dragging;
    private Parent themeRoot;
    private final ListChangeListener<String> themeChanged = change -> inheritTheme();
    private final WeakListChangeListener<String> weakTheme = new WeakListChangeListener<>(themeChanged);
    private final ChangeListener<Parent> rootChanged = (obs, old, root) -> watchTheme(root);
    private final WeakChangeListener<Parent> weakRoot = new WeakChangeListener<>(rootChanged);
    private double zoom = 1, scale = 1, viewX, viewY, startX, startY, startScale;
    private double pressX, pressY, downX, downY, durationMs = 235;
    private Point2D grab;
    private Hit pressed;
    private long lastPulse;
    private double progress = 1, scrollGrab;
    private int scrollAxis;
    private final AnimationTimer timer = new AnimationTimer() {
        @Override public void handle(long now) {
            if (current == null || previous == null || getScene() == null) {
                finish(); return;
            }
            // A speed change affects subsequent pulses only. Never recalculate elapsed motion backwards.
            long stamp = System.nanoTime();
            progress = clamp(progress + (stamp - lastPulse) / (durationMs * 1_000_000), 0, 1);
            lastPulse = stamp;
            if (progress >= 1) finish();
            else paint(easing(progress));
        }
    };

    public VisualBoard() {
        setMinSize(0, 0); setPrefSize(560, 360);
        setAccessibleRole(AccessibleRole.PARENT);
        setOnSelection(null);
        getChildren().add(canvas);
        canvas.setManaged(false);
        canvas.setCursor(Cursor.OPEN_HAND);
        tooltip.setShowDelay(Duration.millis(360));
        tooltip.setHideDelay(Duration.millis(80));
        tooltip.setMaxWidth(420); tooltip.setWrapText(true);
        canvas.setOnContextMenuRequested(e -> {
            e.consume();
            if (dragging) return;
            clearTooltip();
            if (copyPopup != null) copyPopup.hide();
            copyPopup = copyMenu(e.getX(), e.getY(), text -> {
                var content = new ClipboardContent();
                content.putString(text);
                Clipboard.getSystemClipboard().setContent(content);
            });
            copyPopup.setOnHidden(event -> copyPopup = null);
            copyPopup.show(canvas, e.getScreenX(), e.getScreenY());
        });
        canvas.setOnMouseExited(e -> tooltip.hide());
        canvas.setOnMouseMoved(e -> {
            if (copyPopup != null && copyPopup.isShowing()) return;
            int axis = axisAt(e.getX(), e.getY());
            Hit hit = axis == 0 ? hit(e.getX(), e.getY()) : null;
            if (hit == null) clearTooltip();
            else {
                if (tooltip.getText().isEmpty()) Tooltip.install(canvas, tooltip);
                tooltip.setText(hit.info());
            }
            canvas.setCursor(axis == 1 ? Cursor.H_RESIZE : axis == 2 ? Cursor.V_RESIZE :
                    hit != null && !hit.drag() && (hit.toggle() || onSelection != null && hit.selection() != null)
                            ? Cursor.HAND : Cursor.OPEN_HAND);
        });
        canvas.setOnMousePressed(e -> {
            if (e.getButton() != MouseButton.PRIMARY && e.getButton() != MouseButton.MIDDLE) return;
            clearTooltip();
            scrollAxis = axisAt(e.getX(), e.getY());
            if (scrollAxis != 0) {
                pressed = null; grab = null; dragging = true;
                double mouse = scrollAxis == 1 ? e.getX() : e.getY();
                Thumb thumb = thumb(scrollAxis);
                scrollGrab = clamp(mouse - thumb.offset, 0, thumb.length);
                if (scrollGrab == 0 || scrollGrab == thumb.length) {
                    scrollGrab = thumb.length / 2; dragThumb(mouse);
                }
                e.consume(); return;
            }
            pressed = hit(e.getX(), e.getY());
            pressX = e.getX(); pressY = e.getY();
            downX = liveX(); downY = liveY(); dragging = false;
            grab = pressed != null && pressed.drag() && e.getButton() == MouseButton.PRIMARY ? pressed.offset() : null;
        });
        canvas.setOnMouseDragged(e -> {
            if (!e.isPrimaryButtonDown() && !e.isMiddleButtonDown()) return;
            if (scrollAxis != 0) {
                dragThumb(scrollAxis == 1 ? e.getX() : e.getY());
                e.consume(); return;
            }
            double dx = e.getX() - pressX, dy = e.getY() - pressY;
            if (!dragging && hypot(dx, dy) < 3) return;
            if (!dragging) holdView();
            dragging = true;
            canvas.setCursor(Cursor.CLOSED_HAND);
            if (grab != null) {
                settings.moved.put(pressed.node(), grab.add(dx / scale, dy / scale));
                // Rebuild only the destination. Continue the current timeline for all other objects.
                current = new Plan(board, getWidth(), getHeight(), settings);
                paint(easing(progress));
            } else {
                panTo(downX + dx, downY + dy);
            }
            e.consume();
        });
        canvas.setOnMouseReleased(e -> {
            if (e.getButton() != MouseButton.PRIMARY && e.getButton() != MouseButton.MIDDLE) return;
            if (!dragging && pressed != null && e.getButton() == MouseButton.PRIMARY &&
                    e.getClickCount() == 1 && onSelection != null && pressed.selection() != null) {
                onSelection.accept(pressed.selection());
            } else if (!dragging && pressed != null && pressed.toggle() && e.getButton() == MouseButton.PRIMARY
                    && e.getClickCount() == (onSelection == null ? 1 : 2)) {
                if (!settings.folded.add(pressed.node())) settings.folded.remove(pressed.node());
                rebuild(true);
            } else if (!dragging && pressed == null && e.getClickCount() == 2) {
                resetView();
            }
            pressed = null; grab = null; scrollAxis = 0; dragging = false;
            canvas.setCursor(Cursor.OPEN_HAND);
        });
        canvas.setOnScroll(e -> {
            if (e.isControlDown() || e.isShortcutDown() || !e.isShiftDown() && e.getDeltaY() != 0) {
                zoomAt(pow(1.12, clamp(e.getDeltaY() / 40, -3, 3)), e.getX(), e.getY());
                e.consume();
            } else if (current != null && (current.height * scale > getHeight() || current.width * scale > getWidth())) {
                holdView();
                if (e.isShiftDown() || current.height * scale <= getHeight()) panTo(viewX + e.getDeltaY() + e.getDeltaX(), viewY);
                else panTo(viewX + e.getDeltaX(), viewY + e.getDeltaY());
                e.consume();
            }
        });
        sceneProperty().addListener((obs, old, next) -> {
            if (old != null) old.rootProperty().removeListener(weakRoot);
            if (next != null) next.rootProperty().addListener(weakRoot);
            watchTheme(next == null ? null : next.getRoot());
            if (next == null) {
                if (copyPopup != null) copyPopup.hide();
                finish();
            }
        });
    }

    /** Capture the hit and immutable frame now. Playback may advance while the menu is open. */
    ContextMenu copyMenu(double x, double y, Consumer<String> copy) {
        Board snapshot = board;
        Hit target = axisAt(x, y) == 0 ? hit(x, y) : null;
        var menu = new ContextMenu();
        if (target != null) {
            String label = target.selection() == null ? "复制此处信息"
                    : target.selection().toId() == null ? "复制节点信息" : "复制边信息";
            var item = new MenuItem(label);
            item.setOnAction(e -> copy.accept(target.info()));
            menu.getItems().add(item);
        }
        var all = new MenuItem("复制当前画布数据");
        all.setDisable(snapshot.equals(Board.EMPTY));
        all.setOnAction(e -> copy.accept(BoardText.render(snapshot)));
        menu.getItems().add(all);
        return menu;
    }

    private void clearTooltip() {
        if (tooltip.getText().isEmpty()) return;
        tooltip.hide();
        Tooltip.uninstall(canvas, tooltip);
        tooltip.setText("");
    }

    /** In inspection mode clicks select vertices and edges. Double-click a parent to fold it. */
    public void setOnSelection(Consumer<Selection> listener) {
        onSelection = listener;
        setAccessibleHelp("拖动画布平移，滚轮缩放，双击空白处复位。右键复制此处信息或当前画布数据。" +
                (listener == null ? "单击树节点折叠或展开。" : "单击选择节点或边，双击树节点折叠或展开。"));
    }

    /** Show a complete immutable board. Call resetView on algorithm/input changes. */
    public void show(Board board, boolean animate) {
        Board next = Objects.requireNonNullElse(board, Board.EMPTY);
        if (animate && next == this.board && current != null) return;
        this.board = next;
        clearTooltip();
        setAccessibleText(describe(this.board));
        rebuild(animate);
    }

    private static String describe(Board board) {
        var b = new StringBuilder("算法画布");
        for (var l : board.lanes()) b.append("，").append(l.name()).append(" ").append(l.values().size()).append(" 项 ").append(l.pointers());
        for (var g : board.grids()) b.append("，").append(g.name()).append(" ").append(g.rows()).append(" 行 ").append(g.cols()).append(" 列");
        for (var n : board.networks()) b.append("，").append(n.name()).append(" ").append(n.nodes().size()).append(" 个节点");
        return b.toString();
    }

    public void setBars(boolean value) {
        if (settings.bars != value) { settings.bars = value; rebuild(true); }
    }
    private void watchTheme(Parent root) {
        if (themeRoot != null) themeRoot.getStyleClass().removeListener(weakTheme);
        themeRoot = root;
        if (root != null) {
            root.getStyleClass().addListener(weakTheme);
            if (root.getStyleClass().contains("light")) inheritTheme();
        }
    }

    private void inheritTheme() {
        if (themeRoot != null) setLight(themeRoot.getStyleClass().contains("light"));
    }

    public void setLight(boolean value) {
        palette(value, value && themeRoot != null && themeRoot.getStyleClass().contains("beige"));
    }

    /** For embedded uses without scene-root style classes, switch directly between paper and white. */
    public void setBeige(boolean value) { palette(value || light, value); }

    private void palette(boolean nextLight, boolean nextBeige) {
        if (light == nextLight && beige == nextBeige) return;
        light = nextLight; beige = nextBeige;
        ink = new Ink(canvas.getGraphicsContext2D(), light, beige);
        paint(easing(progress));
    }
    public void setReduced(boolean value) { reduced = value; if (value) finish(); }
    public void setDurationMillis(double value) { durationMs = Double.isFinite(value) ? clamp(value, 1, 2000) : 235; }
    public void setGraphView(int mode) {
        if (mode < 0 || mode > 2) throw new IllegalArgumentException("图视图应在 0 到 2 之间");
        if (settings.graphView == mode) return;
        settings.graphView = mode; manual = false; zoom = 1;
        rebuild(false);
    }
    public void expandAll() { settings.folded.clear(); rebuild(true); }
    public void resetView() {
        settings.clear(); zoom = 1; manual = false;
        rebuild(false);
    }
    public void focusActive() {
        finish();
        if (current == null || current.focus == null) return;
        manual = false; settings.held.clear();
        follow(); paint(1);
    }
    /** Linear elapsed fraction of the live transition, or 1 when idle. Read on the FX thread. */
    public double transitionProgress() { return progress; }
    public boolean isAnimating() { return previous != null; }
    public double getZoom() { return zoom; }
    public void zoom(double factor) { zoomAt(factor, getWidth() / 2, getHeight() / 2); }

    private void zoomAt(double factor, double pivotX, double pivotY) {
        if (!(factor > 0) || !Double.isFinite(factor)) return;
        double next = clamp(zoom * factor, .2, 6), ratio = next / zoom;
        if (next == zoom) return;
        clearTooltip(); holdView();
        zoom = next; startScale = scale *= ratio;
        panTo(pivotX - (pivotX - viewX) * ratio, pivotY - (pivotY - viewY) * ratio);
    }

    @Override protected void layoutChildren() {
        if (canvas.getWidth() != getWidth() || canvas.getHeight() != getHeight() || current == null) {
            canvas.setWidth(max(0, getWidth())); canvas.setHeight(max(0, getHeight()));
            rebuild(false);
        }
    }

    private double liveX() { return mix(startX, viewX, easing(progress)); }
    private double liveY() { return mix(startY, viewY, easing(progress)); }
    double liveScale() { return mix(startScale, scale, easing(progress)); }
    Point2D origin() { return new Point2D(liveX(), liveY()); }

    Hit hit(double x, double y) {
        if (current == null) return null;
        double tx = liveX(), ty = liveY(), z = liveScale();
        return current.hit((x - tx) / z, (y - ty) / z, -tx / z, (getWidth() - tx) / z, !manual);
    }

    private void holdView() {
        if (manual) return;
        // The user grabs the scene at its visible coordinates, including mid-transition.
        startX = viewX = liveX(); startY = viewY = liveY(); startScale = scale = liveScale();
        if (current != null) current.hold(-viewX / scale, (getWidth() - viewX) / scale);
        manual = true;
    }

    private void panTo(double x, double y) {
        viewX = x; viewY = y;
        constrain();
        startX = viewX; startY = viewY;
        paint(easing(progress));
    }

    private void follow() {
        viewX = (getWidth() - current.width * scale) / 2;
        viewY = (getHeight() - current.height * scale) / 2;
        if (current.focus != null) {
            if (viewX < 0) viewX = clamp(getWidth() / 2 - current.focus.getX() * scale, viewX * 2, 0);
            if (viewY < 0) viewY = clamp(getHeight() / 2 - current.focus.getY() * scale, viewY * 2, 0);
        } else {
            viewX = max(0, viewX); viewY = max(0, viewY);
        }
    }

    private void constrain() {
        if (current == null) return;
        double width = current.width * scale, height = current.height * scale;
        double padX = .38 * min(getWidth(), width), padY = .38 * min(getHeight(), height);
        viewX = clamp(viewX, min(0, getWidth() - width) - padX, max(0, getWidth() - width) + padX);
        viewY = clamp(viewY, min(0, getHeight() - height) - padY, max(0, getHeight() - height) + padY);
    }

    private void rebuild(boolean animate) {
        timer.stop();
        double part = easing(progress);
        startX = mix(startX, viewX, part);
        startY = mix(startY, viewY, part);
        startScale = mix(startScale, scale, part);
        progress = 1; previous = null;
        if (getWidth() < 1 || getHeight() < 1) { current = null; return; }
        if (animate && !reduced && current != null && !current.blocks.isEmpty() && getScene() != null) previous = current;
        current = new Plan(board, getWidth(), getHeight(), settings);
        if (!manual) {
            double fit = min(getWidth() / current.width, getHeight() / current.height);
            double minimum = current.blocks.size() == 1 && board.lanes().size() == 1 && getHeight() < 230 ? (getHeight() < 148 ? .59 : .68) : .76;
            scale = clamp(fit, minimum, 1) * zoom;
            follow();
        }
        constrain();
        if (previous != null) {
            progress = 0; lastPulse = System.nanoTime(); paint(0); timer.start();
        } else paint(1);
    }

    private static double easing(double fraction) { return .5 - .5 * cos(PI * fraction); }

    private void finish() {
        timer.stop(); progress = 1;
        if (previous != null) { previous = null; paint(1); }
    }

    private void paint(double part) {
        if (current == null) return;
        double w = canvas.getWidth(), h = canvas.getHeight();
        double x = mix(startX, viewX, part), y = mix(startY, viewY, part), z = mix(startScale, scale, part);
        var gc = ink.gc;
        gc.setFill(ink.bg); gc.fillRect(0, 0, w, h);
        gc.setFill(ink.dot);
        for (double tx = 10; tx < w; tx += 22) for (double ty = 10; ty < h; ty += 22) gc.fillRect(tx, ty, 1, 1);
        if (current.blocks.isEmpty()) {
            ink.center("暂无可视化数据", w / 2, h / 2, 14, false, ink.muted, w - 24); return;
        }
        gc.save();
        gc.translate(x, y); gc.scale(z, z);
        current.paint(ink, previous, part, -x / z, -y / z, (w - x) / z, (h - y) / z, !manual);
        gc.restore();
        indicator(x, current.width * z, w, h, false);
        indicator(y, current.height * z, h, w, true);
    }

    private record Thumb(double offset, double length, double travel) {}

    private static Thumb thumb(double pos, double extent, double space) {
        double length = max(20, (space - 12) * space / extent);
        double travel = max(1, space - 12 - length);
        return new Thumb(6 + travel * clamp(-pos / max(1, extent - space), 0, 1), length, travel);
    }

    private Thumb thumb(int axis) {
        return axis == 1 ? thumb(viewX, current.width * scale, getWidth())
                : thumb(viewY, current.height * scale, getHeight());
    }

    private int axisAt(double x, double y) {
        if (current == null) return 0;
        if (x >= getWidth() - 10 && current.height * scale > getHeight() + 1) return 2;
        if (y >= getHeight() - 10 && current.width * scale > getWidth() + 1) return 1;
        return 0;
    }

    private void dragThumb(double mouse) {
        if (current == null) return;
        holdView();
        double fraction = clamp((mouse - 6 - scrollGrab) / thumb(scrollAxis).travel, 0, 1);
        if (scrollAxis == 1) panTo((getWidth() - current.width * scale) * fraction, viewY);
        else panTo(viewX, (getHeight() - current.height * scale) * fraction);
    }

    private void indicator(double pos, double extent, double space, double side, boolean vertical) {
        if (extent <= space + 1) return;
        Thumb thumb = thumb(pos, extent, space);
        if (vertical) ink.box(side - 6, thumb.offset, 3.5, thumb.length, 1.75, ink.dim, null, 0);
        else ink.box(thumb.offset, side - 6, thumb.length, 3.5, 1.75, ink.dim, null, 0);
    }
}
