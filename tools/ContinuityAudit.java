package cn.algostudio.desktop;

import cn.algostudio.core.Frame;
import cn.algostudio.core.Op;
import cn.algostudio.engine.Player;
import cn.algostudio.library.Catalog;
import cn.algostudio.library.CppCatalog;
import cn.algostudio.renderer.VisualBoard;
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

    private record Selection(int index, int size, int source, int target, double speed, Op action,
                             VisualBoard board, int changes, boolean firstVisible) {}

    private static Selection changeLanguage(int slot, boolean cpp) {
        StudyView before = app.current();
        int[] size = SIZES[slot % SIZES.length];
        root.setMinSize(0,0); root.setPrefSize(size[0],size[1]); root.resize(size[0],size[1]);
        int count = before.player.trace().size();
        int index = slot % 13 == 0 ? 0 : slot % 11 == 0 ? count-1 : (29*slot + 11) % count;
        double speed = Player.SPEEDS.get(slot % Player.SPEEDS.size());
        before.transport.selectSpeed(speed); before.speed(speed);
        before.watch.editor.setWrapText(true); before.seek(index); layout();
        validateState(before,(CodeArea)before.watch.editor.lookup(".code-area"));
        var position = CppCatalog.sourcePosition(before.lesson.id(),before.player.trace(),index);
        int target = cpp ? position.cppLine() : position.javaLine();
        int source = before.player.frame().line();
        Op operation = before.player.frame().op();
        int changes = slot % 7 == 0 ? 3 : 1;
        for (int i=0; i<changes; i++) {
            boolean next = i % 2 == 0 ? cpp : !cpp;
            int line = next == cpp ? target : source;
            app.current().watch.language.getItems().get(next ? 1 : 0).fire();
            var after = app.current();
            require(after.cpp == next && after.watch.editor.isCpp() == next, "Language selector");
            require(after.canvas == before.canvas, "Canvas replaced during switch");
            require(after.watch.editor.highlightedLine() == line, before.lesson.id()+" preview L"+line);
        }
        // Measure the first layout on this same FX turn, before a deferred worker callback.
        layout();
        var area = (CodeArea)app.current().watch.editor.lookup(".code-area");
        return new Selection(index,count,source,target,speed,operation,before.canvas,changes,visible(area,target));
    }

    private static void auditSwitches(Path target) throws Exception {
        try (var writer = Files.newBufferedWriter(target)) {
            writer.write("lesson\tto\tstep\ttotal\tfrom_line\tto_line\tspeed\tswitches\tvisible_first_layout\tstatus\n");
            int i = 0, changes = 0, first = 0;
            for (var lesson : Catalog.all()) {
                int slot = i++;
                fx(() -> {
                    if (slot % 6 == 0) app.setTheme(THEMES[(slot / 6) % THEMES.length]);
                    app.open(lesson); return null;
                });
                ready(lesson.id(),false);
                for (boolean cpp : List.of(true,false)) {
                    var selection = fx(() -> changeLanguage(slot*2+(cpp ? 0 : 1),cpp));
                    ready(lesson.id(),cpp);
                    fx(() -> {
                        layout();
                        var view = app.current();
                        var area = (CodeArea)view.watch.editor.lookup(".code-area");
                        validateState(view,area);
                        require(view.player.index() == selection.index() && view.player.trace().size() == selection.size()
                                && view.player.frame().op() == selection.action(), lesson.id()+" step changed");
                        require(view.player.frame().line() == selection.target() && view.player.speed() == selection.speed()
                                && view.canvas == selection.board(), lesson.id()+" switch state");
                        require(visible(area,selection.target()), lesson.id()+" line outside viewport");
                        return null;
                    });
                    require(errors.isEmpty(),errors.toString());
                    changes += selection.changes();
                    if (selection.firstVisible()) first++;
                    writer.write(String.format(Locale.ROOT,"%s\t%s\t%d\t%d\t%d\t%d\t%.2f\t%d\t%b\tPASS\n",
                            lesson.id(),cpp?"C++":"Java",selection.index()+1,selection.size(),selection.source(),
                            selection.target(),selection.speed(),selection.changes(),selection.firstVisible()));
                    writer.flush();
                }
                if (i % 12 == 0) System.out.printf("Lessons %d, menu changes %d, visible on first layout %d/%d%n",
                        i,changes,first,i*2);
            }
        }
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
            if (args.length > 1 && "--switches".equals(args[1])) {
                auditSwitches(target);
                return;
            }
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
