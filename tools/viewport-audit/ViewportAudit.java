package cn.algostudio.audit;

import cn.algostudio.debugger.JavaEditor;
import cn.algostudio.library.Catalog;
import cn.algostudio.library.CppCatalog;
import javafx.application.Platform;
import javafx.scene.Scene;
import javafx.scene.layout.StackPane;
import javafx.scene.text.Font;
import org.fxmisc.richtext.CodeArea;

import java.io.*;
import java.nio.file.*;
import java.util.*;
import java.util.concurrent.*;

/**
 * Inspect one measured JavaFX layout per source event, without a visible window or a user profile.
 * Keep the focused suite independent of Language so the same fixture runs against version 1.1.0.
 */
public final class ViewportAudit {
    private final BufferedWriter report;
    private final Queue<Throwable> errors = new ConcurrentLinkedQueue<>();
    private int checks, late, stale, cropped, tall, fixtures;
    private static final String[] THEMES = {"dark", "light", "beige"};

    @FunctionalInterface interface Suite { void run(ViewportAudit audit) throws Exception; }
    @FunctionalInterface interface Fixture { void run() throws Exception; }

    private ViewportAudit(BufferedWriter report) { this.report = report; }

    static void verify(Path file, Suite suite) throws Exception {
        try (var report = Files.newBufferedWriter(file)) {
            var test = new ViewportAudit(report);
            report.write("suite\tlanguage\tlesson\tlisting\ttheme\tfont\twrap\tsample_step\tline\twidth\theight\ttop\tbottom\tstatus\n");
            var boot = new CountDownLatch(1);
            Platform.startup(() -> {
                Platform.setImplicitExit(false);
                Thread.currentThread().setUncaughtExceptionHandler((thread, error) -> test.errors.add(error));
                boot.countDown();
            });
            try {
                if (!boot.await(20, TimeUnit.SECONDS)) throw new IllegalStateException("JavaFX startup timeout");
                var load = new FutureTask<>(() -> {
                    try (var stream = JavaEditor.class.getResourceAsStream("/fonts/JetBrainsMono-Regular.ttf")) {
                        return Objects.requireNonNull(Font.loadFont(stream, 14), "Bundled font");
                    }
                });
                Platform.runLater(load);
                System.out.println(load.get(20, TimeUnit.SECONDS));
                suite.run(test);
                if (!test.errors.isEmpty()) throw new AssertionError(test.errors.peek());
                System.out.printf("%s  fixtures=%d  checks=%d  late=%d  stale=%d  cropped=%d  tall=%d%n",
                        file.getFileName(), test.fixtures, test.checks, test.late, test.stale, test.cropped, test.tall);
                if (test.checks == 0 || test.late + test.stale + test.cropped > 0)
                    throw new AssertionError("First-layout check failed. See " + file);
            } finally {
                Platform.exit();
            }
        }
    }

    // Drain the event queue between independent fixtures. A single massive FX callback
    // can exhaust the native message queue before the tests have even shut down.
    void fixture(Fixture fixture) throws Exception {
        var task = new FutureTask<Void>(() -> { fixture.run(); return null; });
        Platform.runLater(task);
        task.get(90, TimeUnit.SECONDS);
        report.flush();
        if (!errors.isEmpty()) throw new AssertionError(errors.peek());
        if (++fixtures % 50 == 0) System.out.printf("%d fixtures, %d checks%n", fixtures, checks);
    }

    int checks() { return checks; }

    final class View implements AutoCloseable {
        private final JavaEditor editor;
        private final StackPane root;
        private final CodeArea area;
        private final String prefix;
        private int previous;

        View(JavaEditor editor, String suite, String lang, String id, String listing, int theme, int font,
             int width, int height) {
            this.editor = editor;
            editor.setEditable(false);
            editor.setFontSize(font);
            root = new StackPane(editor);
            root.getStyleClass().add("studio");
            if (theme > 0) root.getStyleClass().add("light");
            if (theme == 2) root.getStyleClass().add("beige");
            root.setStyle("-fx-font-family: 'Microsoft YaHei UI'; -fx-font-size: 13px;");
            root.getStylesheets().add(JavaEditor.class.getResource("/studio.css").toExternalForm());
            new Scene(root, width, height);
            area = (CodeArea)editor.lookup(".code-area");
            prefix = String.join("\t", suite, lang, id, listing, THEMES[theme],
                    Integer.toString(font), Boolean.toString(area.isWrapText())) + "\t";
        }

        void step(int step, int line, int width, int height) throws IOException {
            editor.highlight(line);
            if (previous > 0) root.resize(width, height);
            root.applyCss();
            root.layout();
            int p = line - 1;
            boolean wrong = editor.currentLine() != line || editor.highlightedLine() != line
                    || !area.getParagraph(p).getParagraphStyle().contains("j-active")
                    || previous > 0 && previous != line && area.getParagraph(previous - 1).getParagraphStyle().contains("j-active");
            double top = Double.NaN, bottom = Double.NaN;
            double h = area.getHeight();
            String status;
            if (wrong) {
                status = "STATE";
                stale++;
            } else if (area.allParToVisibleParIndex(p).isEmpty()) {
                status = "MISSING";
                late++;
            } else {
                var gutter = area.getParagraphGraphic(p);
                if (gutter == null || gutter.getParent() == null || !gutter.getStyleClass().contains("j-gutter-active")) {
                    status = "GUTTER";
                    stale++;
                } else {
                    var row = gutter.getParent();
                    var bounds = area.sceneToLocal(row.localToScene(row.getLayoutBounds()));
                    double rowHeight = bounds.getHeight();
                    top = bounds.getMinY();
                    bottom = bounds.getMaxY();
                    if (rowHeight <= 0 || Math.min(h, bottom) - Math.max(0, top) < Math.min(8, rowHeight * .5)) {
                        status = "OFFSCREEN";
                        late++;
                    } else if (top < -.5 || bottom > Math.max(h, rowHeight) + .5) {
                        status = "CROPPED";
                        cropped++;
                    } else if (rowHeight > h) {
                        status = "TALL_TOP";
                        tall++;
                    } else status = "PASS";
                }
            }
            report.write(prefix + (step + 1) + "\t" + line + "\t" + area.getWidth() + "\t" + h
                    + "\t" + top + "\t" + bottom + "\t" + status + "\n");
            checks++;
            previous = line;
            if (status.equals("MISSING") || status.equals("OFFSCREEN")) {
                // Recover only to limit cascaded misses in old builds. This step has already failed.
                root.layout();
                editor.highlight(line);
                root.applyCss();
                root.layout();
            }
        }

        @Override public void close() { root.getChildren().clear(); }
    }

    private void focused() throws Exception {
        var random = new Random(812312);
        int[][] sizes = {{348,203},{319,175},{326,153},{350,146},{235,90},{290,115},{350,200},{284,141},{267,193},{400,350}};
        String[] ids = {"reverse-k","inorder-stack","permutation-sort","combine","kth-largest-bfprt","sum-root-numbers"};
        int[] fonts = {14,16,12,18,20,24,10,30};
        for (var scenario : List.of("fixed","height","both")) {
            for (int k = 0; k < sizes.length; k++) for (int j = 0; j < ids.length; j++) {
                int w = sizes[k][0], h = sizes[k][1], font = fonts[(k / 3 + j / 2) % fonts.length];
                boolean cpp = (k + j) % 2 == 1;
                var lesson = Catalog.get(ids[j]);
                var t = lesson.algorithm().run(lesson.examples().getFirst().input());
                fixture(() -> {
                    var editor = new JavaEditor();
                    editor.setCpp(cpp);
                    editor.setWrapText(true);
                    editor.setCode((cpp ? CppCatalog.get(lesson.id()) : lesson).solution());
                    try (var view = new View(editor, scenario, cpp ? "CPP" : "JAVA", lesson.id(), "Solution", 0, font, w, h)) {
                        int last = 0, width = w, height = h;
                        for (int step = 0; step < t.size() + 14; step++) {
                            int i = step < t.size() ? step : random.nextInt(t.size());
                            int line = cpp ? CppCatalog.sourcePosition(lesson.id(), t, i).cppLine() : t.at(i).line();
                            // Keep the original seeded reproduction sequence, including alternating same-line events.
                            if (last == line && step % 2 == 1) continue;
                            if (step > 0 && !scenario.equals("fixed")) {
                                if (step % 3 != 0) height = h + (random.nextInt(7) - 3) * 12;
                                if (scenario.equals("both") && step % 4 == 1) width = w + (random.nextInt(7) - 3) * 14;
                            }
                            view.step(i, line, width, height);
                            last = line;
                        }
                    }
                });
            }
        }
        if (checks != 9258) throw new AssertionError("Focused fixture sequence changed: " + checks);
    }

    public static void main(String[] args) throws Exception {
        verify(Path.of(args[0]), ViewportAudit::focused);
    }
}
