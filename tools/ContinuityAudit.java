package cn.algostudio.desktop;

import cn.algostudio.core.Frame;
import cn.algostudio.engine.Player;
import cn.algostudio.library.Catalog;
import javafx.animation.AnimationTimer;
import javafx.application.Platform;
import javafx.scene.layout.Region;
import javafx.stage.Stage;
import org.fxmisc.richtext.CodeArea;

import java.nio.file.Files;
import java.nio.file.Path;
import java.util.List;
import java.util.Locale;
import java.util.Queue;
import java.util.concurrent.*;

/**
 * Optional real-time playback check. Uses native JavaFX pulses, never synthetic time.
 * Checks a live RichTextFX paragraph and its gutter after layout, not just an integer
 * in the player. The isolated scene does not take focus from a user's desktop.
 */
public final class ContinuityAudit {
    private static final Queue<Throwable> errors = new ConcurrentLinkedQueue<>();
    private static AlgoStudio app;
    private static Region root;
    private static final String[] TOPICS = {"binary","jump2","rob","daily","quick","combine","list-editor"};
    private static final String[] THEMES = {"黑色","白色","米色"};
    private static final int[] CHANGES = {4,5,6,8,12,18,26};
    private static final int[][] SIZES = {{1366,768},{1076,529},{1440,900},{894,427}};
    private static <T> T fx(Callable<T> action) throws Exception {
        FutureTask<T> future = new FutureTask<>(action);
        Platform.runLater(future);
        return future.get(25,TimeUnit.SECONDS);
    }
    private static void require(boolean value, String error) {
        if (!value) throw new AssertionError(error);
    }
    private static void ready(String id, boolean cpp) throws Exception {
        long deadline = System.nanoTime() + TimeUnit.SECONDS.toNanos(40);
        while (!fx(() -> {
            StudyView s = app.current();
            return s != null && (id == null || id.equals(s.lesson.id())) && s.cpp == cpp && s.ready() && !s.loading;
        })) {
            require(System.nanoTime() < deadline, "Load timeout: " + id + "  " + errors);
            Thread.sleep(25);
        }
    }
    private static void layout() { root.applyCss(); root.layout(); root.layout(); }
    private static void validateState(StudyView s, CodeArea area) {
        Frame f = s.player.frame();
        int line = f.line();
        String point = s.lesson.id() + "#" + f.number() + " L" + line;
        require(s.watch.editor.highlightedLine() == line && s.watch.editor.currentLine() == line, point + " source");
        require(area.getParagraph(line-1).getParagraphStyle().contains("j-active"), point + " style");
        require(area.getParagraphs().stream().filter(p -> p.getParagraphStyle().contains("j-active")).count() == 1, point + " stale frame");
        require(s.explanation.getText().equals(f.explanation()), point + " caption");
        require(s.action.getText().equals(f.op().label), point + " operation");
        require((int)s.transport.line.getValue() == f.number()-1, point + " slider");
        require(s.transport.counter.getText().equals(f.number()+" / "+s.player.trace().size()), point + " counter");
    }
    private static boolean visible(CodeArea area, int line) {
        if (area.allParToVisibleParIndex(line-1).isEmpty()) return false;
        var gutter = area.getParagraphGraphic(line-1);
        if (gutter == null || gutter.getParent() == null || !gutter.getStyleClass().contains("j-gutter-active")) return false;
        var row = gutter.getParent();
        var b = area.sceneToLocal(row.localToScene(row.getLayoutBounds()));
        return b != null && Math.min(area.getHeight(),b.getMaxY()) - Math.max(0,b.getMinY()) >= Math.min(8,b.getHeight()*.5);
    }

    private static String check(boolean cpp, int slot) throws Exception {
        String id = TOPICS[slot], theme = THEMES[(slot+(cpp?1:0)) % 3];
        double speed = Player.SPEEDS.get(slot);
        int[] size = SIZES[(slot+(cpp?1:0))%4];
        fx(() -> { app.setTheme(theme); app.open(Catalog.get(id)); return null; });
        ready(id,cpp);
        var s = fx(() -> app.current());
        CodeArea area = fx(() -> {
            s.watch.editor.setBreakpoints(java.util.Set.of());
            s.watch.editor.setWrapText(true);
            s.transport.selectSpeed(speed); s.speed(speed); s.seek(0);
            root.setMinSize(0,0); root.setPrefSize(size[0],size[1]); root.resize(size[0],size[1]);layout();
            return (CodeArea)s.watch.editor.lookup(".code-area");
        });
        Thread.sleep(275);
        int end = fx(() -> s.player.trace().size()-1);
        int goal = Math.min(end, CHANGES[slot]);
        var done = new CompletableFuture<String>();
        fx(() -> {
            layout(); validateState(s,area);
            var timer = new AnimationTimer() {
                int last = -1, pulses, observed, wrapped, crossings, repeated, source = -1, lag, maxLag;
                boolean seen;
                @Override public void handle(long now) {
                    try {
                        int at = s.player.index();
                        pulses++;
                        require(s.watch.editor.highlightedLine()==s.player.frame().line(),id+" pulse mismatch");
                        int line = s.player.frame().line();
                        if (at != last) {
                            require(at == last+1, id + " event jump " + last + " -> " + at);
                            require(last < 0 || seen, id + " L" + source + " did not enter viewport");
                            if (source == line) repeated++;
                            if (source > 0 && Math.abs(line-source)>3) crossings++;
                            source = line; last = at; seen = false; lag = 0;
                            layout();validateState(s,area);
                        }
                        if (!seen) {
                            layout();
                            if (visible(area,line)) {
                                seen = true; observed++;
                                maxLag = Math.max(maxLag,lag);
                                if (area.getParagraphLinesCount(line-1)>1) wrapped++;
                            } else lag++;
                        }
                        if (at>=goal && seen) {
                            s.pause(); stop();
                            done.complete(String.format(Locale.ROOT,"%s\t%s\t%s\t%dx%d\t%.2f\t%d\t%d\t%d\t%d\t%d\t%d",
                                    cpp?"C++":"Java",id,theme,size[0],size[1],speed,pulses,observed,wrapped,crossings,repeated,maxLag));
                        }
                    } catch(Throwable failure) { stop(); s.pause(); done.completeExceptionally(failure); }
                }
            };
            timer.start();s.toggle();return null;
        });
        String report = done.get(60,TimeUnit.SECONDS);
        List<Integer> jumps = List.of(end,0,end/2,Math.max(0,end/2-1),end-1,1,0,end/3,goal);
        for (int pos:jumps) {
            fx(() -> {s.seek(pos);layout();validateState(s,area);return null;});
            Thread.sleep(135);
            fx(() -> {
                layout();validateState(s,area);
                require(s.player.index()==pos && visible(area,s.player.frame().line()),id+" seek "+pos+" L"+s.player.frame().line());
                return null;
            });
        }
        return report + "\t" + jumps.size() + "\tPASS";
    }

    public static void main(String[] args) throws Exception {
        Path target = Path.of(args[0]).toAbsolutePath();
        Files.createDirectories(target.getParent());
        Path data = Files.createTempDirectory(target.getParent(),"continuity-profile-");
        System.setProperty("algostudio.home",data.toString());
        var boot = new CountDownLatch(1);
        Platform.startup(() -> {
            Platform.setImplicitExit(false);
            Thread.currentThread().setUncaughtExceptionHandler((thread,error) -> errors.add(error));
            boot.countDown();
        });
        if (!boot.await(20,TimeUnit.SECONDS)) throw new IllegalStateException("JavaFX startup");
        try {
            app = fx(AlgoStudio::new); app.init();
            fx(() -> {
                var stage = new Stage();app.create(stage,false);
                app.reduced=false;root=(Region)stage.getScene().getRoot();
                return null;
            });
            ready(null,false);
            try (var writer = Files.newBufferedWriter(target)) {
                writer.write("language\tlesson\ttheme\tlogical_size\tspeed\tpulses\tvisible_events\twrapped\tline_jumps_gt3\tsame_line\textra_layout_pulses\tseeks\tstatus\n");
                for (boolean cpp:List.of(false,true)) {
                    if (cpp) {
                        fx(() -> {app.current().watch.language.getItems().get(1).fire();return null;});
                        ready(null,true);
                    }
                    for (int slot=0;slot<Player.SPEEDS.size();slot++) {
                        String row = check(cpp,slot);
                        writer.write(row+"\n");writer.flush();System.out.println(row);
                        require(errors.isEmpty(),errors.toString());
                    }
                }
            }
        } finally {
            if (app!=null) fx(() -> {app.stop();return null;});
            Platform.exit();
        }
        require(errors.isEmpty(),errors.toString());
    }
}
