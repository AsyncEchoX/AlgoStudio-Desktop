package cn.algostudio.desktop;

import cn.algostudio.debugger.JavaEditor;
import javafx.animation.AnimationTimer;
import javafx.application.Platform;
import javafx.event.ActionEvent;
import javafx.scene.Node;
import javafx.scene.control.*;
import javafx.scene.layout.Region;
import javafx.stage.Stage;
import org.fxmisc.richtext.CodeArea;

import java.nio.file.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.AtomicReference;

/** Exercise the published Java and SQL lessons through the same controls a student uses.
 * Compile against the desktop classpath and run in a separate JavaFX JVM. */
public final class NowcoderMotionAudit {
    private static AlgoStudio app;
    private static Region root;
    private static final AtomicReference<Throwable> crash = new AtomicReference<>();
    private static final StringBuilder rows = new StringBuilder(
            "lesson\tvariant\tfrom\tto\trate\tintermediate_positions\telapsed_ms\n");
    private static int motions;

    private static void require(boolean ok, String label) {
        if (!ok) throw new AssertionError(label);
        if (crash.get() != null) throw new AssertionError("FX thread", crash.get());
    }

    private static <T> T fx(Callable<T> task) throws Exception {
        var job = new FutureTask<>(task);
        Platform.runLater(job);
        return job.get(60, TimeUnit.SECONDS);
    }

    private static void layout() {
        root.applyCss();
        root.layout();
        root.layout();
    }

    private static Node node(String id) {
        return Objects.requireNonNull(root.lookup("#" + id), id);
    }

    private static void fire(String name) {
        ((Button) node(name)).fire();
        layout();
    }

    private static void open() {
        app = new AlgoStudio();
        app.init();
        app.create(new Stage(), false);
        root = (Region) app.window.getScene().getRoot();
        root.setPrefSize(1240, 734);
        root.resize(1240, 734);
        layout();
        app.reduced = false;
        fire("nav-companies");
        fire("nc-tab");
        fire("ct-tab");
        require(!node("nc-tab").isDisabled(), "cancel pending request");
        fire("nc-tab");
    }

    private static void selectAll() {
        layout();
        var modes = (ComboBox<?>) node("nc-mode");
        modes.getSelectionModel().select(modes.getItems().indexOf(NowcoderBank.ALL_MODES));
        layout();
    }

    private static void choose(String id) {
        var search = (TextField) node("nc-search");
        search.setText(id);
        search.fireEvent(new ActionEvent());
        layout();
        var tasks = (ListView<?>) node("nc-tasks");
        require(tasks.getItems().size() == 1, "find " + id);
        tasks.getSelectionModel().select(0);
        fire("nc-open");
    }

    private static Region band() {
        return (Region) node("nc-code").lookup(".j-execution-slide");
    }

    private static void settled(int line) {
        var ed = (JavaEditor) node("nc-code");
        var area = (CodeArea) ed.lookup(".code-area");
        require(ed.highlightedLine() == line && ed.breakpoints().isEmpty(), "editor line " + line);
        require(area.allParToVisibleParIndex(line - 1).isPresent(), "viewport " + line);
        require(area.getParagraph(line - 1).getParagraphStyle().contains("j-active"), "row " + line);
        require(area.getParagraphGraphic(line - 1).getStyleClass().contains("j-gutter-active"), "gutter " + line);
    }

    private static CompletableFuture<Void> track(String id, NowcoderGuide.Example example,
                                                  int step, String rate, boolean rapid) {
        var target = example.steps().get(step);
        var editor = (JavaEditor) node("nc-code");
        int from = editor.highlightedLine(), to = target.line();
        var speed = (ComboBox<?>) node("nc-rate");
        int speedIndex = speed.getItems().indexOf(rate);
        require(speedIndex >= 0, "speed " + rate);
        speed.getSelectionModel().select(speedIndex);
        var bar = band();
        require(!bar.isVisible(), "previous movement unfinished");
        if (rapid) {
            fire("nc-next");
            fire("nc-next");
            fire("nc-next");
        } else {
            ((Slider) node("nc-seek")).setValue(step);
            layout();
        }
        var status = (Label) node("nc-step-heading");
        require(status.getText().equals(target.title()) && editor.highlightedLine() == to, "step " + step);
        require(bar.isVisible() || app.reduced || from == to, "missing transition " + from + " -> " + to);
        var result = new CompletableFuture<Void>();
        new AnimationTimer() {
            final Set<Long> positions = new HashSet<>();
            long first;

            @Override public void handle(long now) {
                try {
                    if (first == 0) first = now;
                    long ms = (now - first) / 1_000_000;
                    require(ms < 1600, "stalled transition");
                    if (bar.isVisible()) {
                        require(!app.reduced, "motion while disabled");
                        positions.add(Math.round(10 * bar.getLayoutY()));
                        return;
                    }
                    stop();
                    layout();
                    settled(to);
                    if (!app.reduced && from != to) {
                        require(positions.size() >= 3, id + " skipped " + from + " -> " + to);
                        motions++;
                        rows.append(id).append('\t').append(example.variant()).append('\t').append(from)
                            .append('\t').append(to).append('\t').append(rate).append('\t')
                            .append(positions.size()).append('\t').append(ms).append('\n');
                        System.out.printf("%s %s L%d -> L%d %d positions %d ms%n", id, rate, from, to, positions.size(), ms);
                    }
                    result.complete(null);
                } catch (Throwable error) {
                    stop();
                    result.completeExceptionally(error);
                }
            }
        }.start();
        return result;
    }

    public static void main(String[] args) throws Exception {
        var target = Path.of(args[0]).toAbsolutePath();
        Files.createDirectories(target.getParent());
        System.setProperty("algostudio.home", Files.createTempDirectory(target.getParent(), "isolated-nc-").toString());
        Platform.startup(() -> {
            Platform.setImplicitExit(false);
            Thread.currentThread().setUncaughtExceptionHandler((t, e) -> crash.compareAndSet(null, e));
        });
        try {
            fx(() -> { open(); return null; });
            long deadline = System.nanoTime() + TimeUnit.SECONDS.toNanos(12);
            while (fx(() -> node("nc-tab").isDisabled())) {
                require(System.nanoTime() < deadline, "load reports");
                Thread.sleep(15);
            }
            fx(() -> { selectAll(); return null; });
            for (String id : List.of("nc-6638660ce3a7", "nc-1f26c864c525", "nc-274286f80457", "nc-01232d67f861")) {
                var example = NowcoderGuide.load(id).examples().getFirst();
                fx(() -> { choose(id); return null; });
                fx(() -> { layout(); return null; });
                List<String> rates = List.of("0.5×", "0.75×", "1×", "1.5×", "2×", "4×");
                int[] steps = {1, 2, 0, 3, example.steps().size() - 1, 0};
                for (int i = 0; i < steps.length; i++) {
                    int n = i;
                    fx(() -> track(id, example, steps[n], rates.get(n), n == 3)).get(6, TimeUnit.SECONDS);
                }
                fx(() -> { app.reduced = true; app.companiesView.theme(); return null; });
                fx(() -> track(id, example, 1, "1×", false)).get(6, TimeUnit.SECONDS);
                fx(() -> {
                    app.reduced = false;
                    app.companiesView.theme();
                    fire("nc-return");
                    return null;
                });
            }
            require(motions >= 20, "insufficient transitions");
            Files.writeString(target, rows);
            System.out.println("PASS " + motions + " Java and SQL transitions, rapid input, reduced motion");
        } finally {
            try {
                fx(() -> { if (app != null) app.stop(); return null; });
            } finally {
                Platform.exit();
            }
        }
    }
}
