package cn.algostudio.debugger;

import javafx.animation.Animation;
import javafx.animation.PauseTransition;
import javafx.beans.InvalidationListener;
import javafx.beans.Observable;
import javafx.scene.Node;
import javafx.stage.Stage;
import javafx.stage.Window;
import javafx.util.Duration;

import java.util.ArrayList;
import java.util.List;

/** JavaFX-thread one-shot clock. The next delay starts only when a snapshot is available. */
final class AnimationClock {
    enum Mode { OFF, LIVE, HISTORY }

    private final Node owner;
    private final Runnable advance;
    private final Runnable onHidden;
    private final PauseTransition delay = new PauseTransition();
    private final List<Observable> watched = new ArrayList<>();
    private final InvalidationListener hidden = ignored -> interrupt();
    private Mode mode = Mode.OFF;
    private double interval = 800;

    AnimationClock(Node owner, Runnable advance, Runnable onHidden) {
        this.owner = owner;
        this.advance = advance;
        this.onHidden = onHidden;
        delay.setOnFinished(e -> {
            if (!active()) return;
            if (!visible()) interrupt();
            else advance.run();
        });
    }

    boolean active() { return mode != Mode.OFF; }
    Mode mode() { return mode; }
    double interval() { return interval; }
    void speed(double factor) {
        interval = 800.0 / factor;
        if (delay.getStatus() == Animation.Status.RUNNING) schedule();
    }

    boolean start(Mode requested) {
        stop();
        if (!visible()) return false;
        mode = requested;
        watch(owner.sceneProperty());
        for (Node node = owner; node != null; node = node.getParent()) {
            watch(node.visibleProperty());
            watch(node.parentProperty());
        }
        var scene = owner.getScene();
        watch(scene.windowProperty());
        var window = scene.getWindow();
        if (window != null) watch(window.showingProperty());
        if (window instanceof Stage stage) watch(stage.iconifiedProperty());
        return true;
    }

    private void watch(Observable observable) {
        watched.add(observable);
        observable.addListener(hidden);
    }

    private boolean visible() {
        if (owner.getScene() == null) return false;
        for (Node node = owner; node != null; node = node.getParent()) if (!node.isVisible()) return false;
        Window window = owner.getScene().getWindow();
        // A Scene can also be rendered directly for offline captures and tests.
        return window == null || window.isShowing() && !(window instanceof Stage stage && stage.isIconified());
    }

    void schedule() {
        if (!active()) return;
        if (!visible()) { interrupt(); return; }
        delay.stop();
        delay.setDuration(Duration.millis(interval));
        delay.playFromStart();
    }

    private void interrupt() {
        if (!active()) return;
        stop();
        onHidden.run();
    }

    void stop() {
        mode = Mode.OFF;
        delay.stop();
        for (Observable property : watched) property.removeListener(hidden);
        watched.clear();
    }
}
