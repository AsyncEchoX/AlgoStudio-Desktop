package cn.algostudio.desktop;

import cn.algostudio.core.Frame;
import cn.algostudio.core.Language;
import cn.algostudio.core.Op;
import cn.algostudio.core.PlaybackRates;
import cn.algostudio.debugger.JavaEditor;
import cn.algostudio.engine.Player;
import cn.algostudio.library.Catalog;
import cn.algostudio.library.CodeTop;
import javafx.scene.control.Label;
import javafx.scene.control.MenuButton;
import javafx.scene.control.SplitPane;
import javafx.scene.layout.BorderPane;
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
    private static final String[] TOPICS = {"binary","jump2","reverse","rob","daily","quick","combine","list-editor"};
    private static final String[] THEMES = {"黑色","白色","米色"};
    private static final int[] CHANGES = {4,5,7,6,8,12,18,26};
    private static final int[][] SIZES = {{1366,768},{1076,529},{1440,900},{894,427}};
    private static <T> T fx(Callable<T> action) throws Exception {
        FutureTask<T> future = new FutureTask<>(action);
        Platform.runLater(future);
        return future.get(25,TimeUnit.SECONDS);
    }
    private static void require(boolean value, String error) {
        if (!value) throw new AssertionError(error);
    }
    private static void ready(String id, Language lang) throws Exception {
        long deadline = System.nanoTime() + TimeUnit.SECONDS.toNanos(40);
        while (!fx(() -> {
            StudyView s = app.current();
            return s != null && (id == null || id.equals(s.lesson.id())) && s.language == lang && s.ready() && !s.loading;
        })) {
            require(System.nanoTime() < deadline, "Load timeout: " + id + "  " + errors);
            Thread.sleep(25);
        }
    }
    private static void layout() { root.applyCss(); root.layout(); root.layout(); }
    private static void layoutPlayback(StudyView active) {
        // A detached Stage needs an explicit pass. Styling every hidden tab twice per event
        // distorts pulse timing. Full-scene CSS still runs on resize, theme and language changes.
        active.applyCss();
        root.layout();
        root.layout();
    }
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
    private static String position(CodeArea area,int line) {
        StringBuilder text=new StringBuilder();
        int index=line-1, count=area.getVisibleParagraphs().size();
        var number=area.getParagraphGraphic(index);
        text.append(String.format(Locale.ROOT,"editor %.1f×%.1f ",area.getWidth(),area.getHeight()));
        if(count>0)text.append("rows ").append(area.visibleParToAllParIndex(0)+1).append("..")
                    .append(area.visibleParToAllParIndex(count-1)+1);
        if(number!=null && number.getParent()!=null) {
            var row=number.getParent();
            var b=area.sceneToLocal(row.localToScene(row.getLayoutBounds()));
            text.append(" gutter ").append(number.getStyleClass());
            if(b!=null)text.append(String.format(Locale.ROOT," y [%.1f, %.1f]",b.getMinY(),b.getMaxY()));
        } else text.append(" missing gutter");
        return text.toString();
    }
    private static boolean visible(CodeArea area, int line) {
        if (area.allParToVisibleParIndex(line-1).isEmpty()) return false;
        var gutter = area.getParagraphGraphic(line-1);
        if (gutter == null || gutter.getParent() == null || !gutter.getStyleClass().contains("j-gutter-active")) return false;
        var row = gutter.getParent();
        var b = area.sceneToLocal(row.localToScene(row.getLayoutBounds()));
        return b != null && Math.min(area.getHeight(),b.getMaxY()) - Math.max(0,b.getMinY()) >= Math.min(8,b.getHeight()*.5);
    }

    /** Intervals of JavaFX pulses while playing. Excludes seeks and time spent loading a lesson. */
    private static final class PulseTimes {
        private long[] gaps = new long[512];
        private int count, above50;
        void record(long gap){
            if(count==gaps.length)gaps=java.util.Arrays.copyOf(gaps,count*2);
            gaps[count++]=gap;
            if(gap>50_000_000L)above50++;
        }
        private double percentile(double p){
            return count==0?0:gaps[(int)Math.ceil(count*p)-1]/1e6;
        }
        String columns(long elapsed){
            java.util.Arrays.sort(gaps,0,count);
            return String.format(Locale.ROOT,"\t%.1f\t%.1f\t%.1f\t%.1f\t%d",
                    elapsed/1e6,percentile(.5),percentile(.95),percentile(1),above50);
        }
    }
    // Change the real menu during playback. Never set the Player rate directly in this test.
    private static void auditSpeedChanges(Path target) throws Exception {
        String id = "path-sum-list";
        double[] rates = {.5, .5, .75, .75, 1, .75, .5, .75, 1.5, .75, .5, .75};
        try (var writer = Files.newBufferedWriter(target)) {
            writer.write("language\tlesson\tstep\tspeed\ttarget_ms\telapsed_ms\tline\tstatus\n");
            for (Language lang : Language.values()) {
                if (lang != Language.JAVA) {
                    fx(() -> {app.current().watch.language.getItems().get(lang.ordinal()).fire(); return null;});
                    ready(null, lang);
                }
                fx(() -> {
                    app.setTheme(THEMES[lang.ordinal()]);
                    app.openWithInput(id, Catalog.get(id).examples().getFirst().input());
                    return null;
                });
                ready(id, lang);
                StudyView view = fx(app::current);
                CodeArea area = fx(() -> {
                    view.watch.editor.setBreakpoints(java.util.Set.of());
                    view.watch.editor.setWrapText(true);
                    view.seek(0);
                    root.setMinSize(0, 0); root.setPrefSize(1076, 529); root.resize(1076, 529);
                    layout();
                    return (CodeArea)view.watch.editor.lookup(".code-area");
                });
                Thread.sleep(250);
                var done = new CompletableFuture<String>();
                fx(() -> {
                    layoutPlayback(view);
                    validateState(view, area);
                    require(view.player.trace().size() > rates.length, id+" short trace");
                    var menu = (javafx.scene.control.ComboBox<?>)view.transport.lookup("#playback-speed");
                    view.transport.selectSpeed(rates[0]);
                    var timer = new AnimationTimer() {
                        long previous;
                        int last;
                        final StringBuilder rows = new StringBuilder();
                        @Override public void handle(long now) {
                            try {
                                int at = view.player.index();
                                int line = view.player.frame().line();
                                double rate = rates[last];
                                require(view.watch.editor.highlightedLine()==line, lang+" stale highlight");
                                require(view.player.speed()==rate && PlaybackRates.label(rate).equals(menu.getValue()),
                                        lang+" speed menu mismatch");
                                if (previous==0) {
                                    previous = now;
                                    require(at==0, lang+" missed first frame");
                                }
                                if (at==last) return;
                                require(at==last+1, lang+" jumped from "+last+" to "+at);
                                double elapsed = (now-previous)/1e6;
                                double interval = 1050.0/rate;
                                previous = now;
                                // Allow for one late callback. Keep raw timings for busy desktops.
                                require(elapsed >= interval-80 && elapsed < interval+450, lang+" step "+at+" took "+elapsed);
                                layoutPlayback(view);
                                validateState(view, area);
                                require(visible(area, line), lang+" missed first layout");
                                rows.append(String.format(Locale.ROOT,"%s\t%s\t%d\t%.2f\t%.2f\t%.2f\t%d\tPASS\n",
                                        lang.label(),id,at+1,rate,interval,elapsed,line));
                                last = at;
                                if (last==rates.length) {
                                    view.pause(); stop(); done.complete(rows.toString()); return;
                                }
                                view.transport.selectSpeed(rates[at]);
                                require(view.player.playing() && view.player.index()==at, lang+" moved or stopped");
                                require(view.watch.editor.highlightedLine()==line, lang+" highlight changed on rate selection");
                            } catch (Throwable failure) {
                                stop(); done.completeExceptionally(failure);
                            }
                        }
                    };
                    timer.start();
                    view.toggle();
                    return null;
                });
                String rows = done.get(60, TimeUnit.SECONDS);
                writer.write(rows); writer.flush();
                System.out.print(rows);
                require(errors.isEmpty(), errors.toString());
            }
        }
    }
    private static String check(Language lang, int slot, String id, boolean allSteps) throws Exception {
        String theme = THEMES[(slot+lang.ordinal()) % 3];
        double speed = allSteps ? Player.SPEEDS.getLast() : Player.SPEEDS.get(slot);
        int[] size = SIZES[(slot+lang.ordinal())%4];
        var lesson = Catalog.get(id);
        String input = lesson.examples().getFirst().input();
        var ranked = CodeTop.forProblem(id);
        if (allSteps && ranked.isPresent() && !ranked.get().preferred(id)) {
            var group=ranked.get();
            if (!fx(() -> app.current()!=null && !app.current().lesson.id().equals(id)
                    && CodeTop.forProblem(app.current().lesson.id())
                    .map(e -> e.rank()==group.rank()).orElse(false))) {
                fx(() -> {app.openWithInput(group.lessonId(),group.lesson().examples().getFirst().input());return null;});
                ready(group.lessonId(),lang);
                // A resumed run may start on an alternate before the preferred tab has had a pulse.
                fx(() -> {layout();return null;});
            }
        }
        fx(() -> {
            app.setTheme(theme);
            if (allSteps && ranked.isPresent() && !ranked.get().preferred(id)) {
                StudyView from = app.current();
                var menu = (MenuButton)from.lookup("#method-select");
                require(menu != null, id + " method selector not mounted");
                var option = menu.getItems().stream().filter(m -> ("solve-"+id).equals(m.getId()))
                        .findFirst().orElseThrow();
                require(!option.isDisable(), id+" switch disabled");
                option.fire();
            } else if(allSteps) {
                // Opening a saved tab normally restores its progress. Start the timed run explicitly.
                app.openWithInput(id,input);
            } else app.open(lesson);
            return null;
        });
        ready(id,lang);
        if (allSteps && ranked.isPresent()) {
            var entry = ranked.orElseThrow();
            boolean different = fx(() -> {
                StudyView view=app.current();
                layout();
                var menu=(MenuButton)view.lookup("#method-select");
                var badge=(Label)view.lookup("#codetop-rank");
                require(menu.getItems().size()==entry.methods().size(),id+" method count");
                require(menu.getItems().getFirst().getText().startsWith("最优解"),id+" preferred order");
                require(menu.getItems().stream().filter(m->m.isDisable()).count()==1,id+" active option");
                require(menu.getItems().stream().anyMatch(m->m.isDisable()&&m.getId().equals("solve-"+id)),id+" active solver");
                require(badge.getText().contains(entry.frequency()+" 次"),id+" frequency");
                require(view.player.index()==0,id+" initial step");
                if (view.input.equals(input)) return false;
                view.runFromStart(input);
                return true;
            });
            if (different) ready(id,lang);
        } else if (allSteps) {
            fx(() -> {
                StudyView view=app.current();
                require(view.player.index()==0 && view.input.equals(input),id+" first example");
                return null;
            });
        }
        var s = fx(() -> app.current());
        CodeArea area = fx(() -> {
            s.watch.editor.setBreakpoints(java.util.Set.of());
            s.watch.editor.setWrapText(true);
            s.transport.selectSpeed(speed); s.speed(speed); s.seek(0);
            root.setMinSize(0,0); root.setPrefSize(size[0],size[1]); root.resize(size[0],size[1]);layout();
            if (allSteps) {
                // A skipped lesson changes the preceding window size. Restore the application's
                // default divider positions after resizing, before measuring a timed playback.
                var learn=(SplitPane)((BorderPane)root).getCenter();
                if (!learn.getDividers().isEmpty()) learn.setDividerPositions(.18);
                layout();
                s.resetLayout();
                layout();
            }
            return (CodeArea)s.watch.editor.lookup(".code-area");
        });
        Thread.sleep(275);
        int end = fx(() -> s.player.trace().size()-1);
        int goal = allSteps ? end : Math.min(end, CHANGES[slot]);
        var done = new CompletableFuture<String>();
        fx(() -> {
            layout(); validateState(s,area);
            var slide = (Region)area.lookup(".j-execution-slide");
            require(slide != null && slide.isMouseTransparent(),id+" execution frame");
            var timer = new AnimationTimer() {
                int last = -1, pulses, observed, wrapped, crossings, repeated, source = -1, lag, maxLag;
                boolean seen;
                String firstMiss="";
                long started, previous;
                final PulseTimes intervals=new PulseTimes();
                @Override public void handle(long now) {
                    try {
                        int at = s.player.index();
                        if (pulses==0) started=now;
                        else if(allSteps) intervals.record(now-previous);
                        previous=now;
                        pulses++;
                        require(s.watch.editor.highlightedLine()==s.player.frame().line(),id+" pulse mismatch");
                        int line = s.player.frame().line();
                        if (at != last) {
                            require(at == last+1, id + " event jump " + last + " -> " + at);
                            require(last < 0 || seen, id + " L" + source + " did not enter viewport");
                            if (source>0 && source!=line) {
                                require(slide.isVisible(),lang.label()+" "+id+" #"+at+" L"+source+" -> L"+line+" missing slide");
                            }
                            if (source == line) repeated++;
                            if (source > 0 && Math.abs(line-source)>3) crossings++;
                            source = line; last = at; seen = false; lag = 0;
                        }
                        if (!seen) {
                            layoutPlayback(s);
                            validateState(s,area);
                            if (visible(area,line)) {
                                seen = true; observed++;
                                maxLag = Math.max(maxLag,lag);
                                int rows = area.getParagraphLinesCount(line-1);
                                require(area.isWrapText() && rows>=1 && area.getWidth()>0, id+" invalid wrapped paragraph L"+line);
                                if (rows>1) wrapped++;
                            } else {
                                // Capture the failed layout immediately. A later pulse must never turn
                                // this into a passing result, even if virtualized rows catch up.
                                if (firstMiss.isEmpty()) firstMiss=" #"+(at+1)+" L"+line+" "+theme+
                                        " "+size[0]+"x"+size[1]+" "+position(area,line);
                                lag++;
                            }
                        }
                        if (at>=goal && seen) {
                            s.pause(); stop();
                            if (allSteps) require(observed==end+1,id+" skipped event");
                            require(maxLag==0,lang.label()+" "+id+" missed first layout, lag "+maxLag+firstMiss);
                            String timing=allSteps ? intervals.columns(now-started) : "";
                            done.complete(String.format(Locale.ROOT,"%s\t%s\t%s\t%dx%d\t%.2f\t%d\t%d\t%d\t%d\t%d\t%d",
                                    lang.label(),id,theme,size[0],size[1],speed,pulses,observed,wrapped,crossings,repeated,maxLag)+timing);
                        }
                    } catch(Throwable failure) { stop(); s.pause(); done.completeExceptionally(failure); }
                }
            };
            timer.start();s.toggle();return null;
        });
        String report = done.get(60L+(long)Math.ceil(goal*1.8/speed),TimeUnit.SECONDS);
        List<Integer> jumps = List.of(end,0,end/2,Math.max(0,end/2-1),end-1,1,0,end/3,goal);
        for (int pos:jumps) {
            fx(() -> {s.seek(pos);layoutPlayback(s);validateState(s,area);return null;});
            Thread.sleep(135);
            fx(() -> {
                layoutPlayback(s);validateState(s,area);
                require(s.player.index()==pos && visible(area,s.player.frame().line()),id+" seek "+pos+" L"+s.player.frame().line());
                return null;
            });
        }
        return report + "\t" + jumps.size() + "\tPASS";
    }

    private record Selection(Language from, int index, int size, int source, int target, double speed, Op action,
                             VisualBoard board, int changes, boolean firstVisible) {}

    private static Selection changeLanguage(int slot, Language lang) {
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
        int target = position.line(lang);
        int source = before.player.frame().line();
        Op operation = before.player.frame().op();
        int changes = slot % 7 == 0 ? 3 : 1;
        for (int i=0; i<changes; i++) {
            Language next = i % 2 == 0 ? lang : before.language;
            int line = position.line(next);
            app.current().watch.language.getItems().get(next.ordinal()).fire();
            var after = app.current();
            require(after.language == next && after.watch.editor.language() == next, "Language selector");
            require(after.canvas == before.canvas, "Canvas replaced during switch");
            require(after.watch.editor.highlightedLine() == line, before.lesson.id()+" preview L"+line);
        }
        // Measure the first layout on this same FX turn, before a deferred worker callback.
        layout();
        var area = (CodeArea)app.current().watch.editor.lookup(".code-area");
        return new Selection(before.language,index,count,source,target,speed,operation,before.canvas,changes,visible(area,target));
    }

    private static void auditSwitches(Path target) throws Exception {
        try (var writer = Files.newBufferedWriter(target)) {
            writer.write("lesson\tfrom\tto\tstep\ttotal\tfrom_line\tto_line\tspeed\tswitches\tvisible_first_layout\tstatus\n");
            int i = 0, changes = 0, first = 0;
            for (var lesson : Catalog.all()) {
                int slot = i++;
                fx(() -> {
                    if (slot % 6 == 0) app.setTheme(THEMES[(slot / 6) % THEMES.length]);
                    app.open(lesson); return null;
                });
                ready(lesson.id(),Language.JAVA);
                // A complete directed cycle across all six language pairs, ending on Java.
                int direction=0;
                for (Language lang : List.of(Language.CPP, Language.PYTHON, Language.JAVA,
                        Language.PYTHON, Language.CPP, Language.JAVA)) {
                    int round=6*slot+direction++;
                    var selection = fx(() -> changeLanguage(round,lang));
                    ready(lesson.id(),lang);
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
                    require(selection.firstVisible(),lesson.id()+" line not visible on first layout");
                    first++;
                    writer.write(String.format(Locale.ROOT,"%s\t%s\t%s\t%d\t%d\t%d\t%d\t%.2f\t%d\t%b\tPASS\n",
                            lesson.id(),selection.from().label(),lang.label(),selection.index()+1,selection.size(),selection.source(),
                            selection.target(),selection.speed(),selection.changes(),selection.firstVisible()));
                    writer.flush();
                }
                if (i % 12 == 0 || i==Catalog.all().size()) System.out.printf("Lessons %d, menu changes %d, visible on first layout %d/%d%n",
                        i,changes,first,i*6);
            }
        }
    }

    // Exercise the menu while the real timeline is running, not just after a seek.
    private static void auditLiveSwitches(Path target) throws Exception {
        Language[] cycle={Language.CPP, Language.PYTHON, Language.JAVA,
                Language.PYTHON, Language.CPP, Language.JAVA};
        try (var writer=Files.newBufferedWriter(target)) {
            writer.write("lesson\tfrom\tto\tspeed\tstep\tfrom_line\tto_line\tnext_step\tnext_line\tstatus\n");
            int i=0;
            for (String id:Catalog.STARS) {
                int slot=i++;
                fx(() -> {
                    app.setTheme(THEMES[slot%THEMES.length]);
                    app.openWithInput(id,Catalog.get(id).examples().getFirst().input());
                    return null;
                });
                ready(id,Language.JAVA);
                for (int j=0; j<cycle.length; j++) {
                    Language next=cycle[j];
                    int round=slot*cycle.length+j;
                    double rate=Player.SPEEDS.get(round%Player.SPEEDS.size());
                    var done=new CompletableFuture<String>();
                    fx(() -> {
                        StudyView src=app.current();
                        int[] size=SIZES[round%SIZES.length];
                        root.setMinSize(0,0); root.setPrefSize(size[0],size[1]); root.resize(size[0],size[1]);
                        int count=src.player.trace().size();
                        int at=1+(round*13)%(count-3);
                        int from=src.player.trace().at(at).line();
                        int to=CppCatalog.sourcePosition(id,src.player.trace(),at).line(next);
                        int follow=CppCatalog.sourcePosition(id,src.player.trace(),at+1).line(next);
                        Op op=src.player.trace().at(at).op();
                        src.watch.editor.setWrapText(true);
                        src.watch.editor.setBreakpoints(java.util.Set.of());
                        src.transport.selectSpeed(rate);
                        src.seek(at-1);
                        layout();
                        var timer=new AnimationTimer() {
                            boolean switched, resumed;
                            @Override public void handle(long now) {
                                try {
                                    StudyView view=app.current();
                                    if (!switched) {
                                        require(view==src && src.player.playing() && src.player.speed()==rate, id+" start");
                                        if (src.player.index()==at-1) return;
                                        require(src.player.index()==at && src.player.frame().line()==from, id+" first move");
                                        layoutPlayback(src);
                                        var before=(CodeArea)src.watch.editor.lookup(".code-area");
                                        validateState(src,before);
                                        require(visible(before,from),id+" before switch");
                                        var origin=src.watch.editor.highlightBounds().orElseThrow();
                                        src.watch.language.getItems().get(next.ordinal()).fire();
                                        view=app.current();
                                        layout();
                                        var band=(Region)view.watch.editor.lookup(".j-execution-slide");
                                        require(band.isVisible() && Math.abs(band.getLayoutY()-origin.getMinY())<1,
                                                id+" "+next+" missing position on language change: origin "+origin+" current "+band.getBoundsInParent()+" visible "+band.isVisible()+" viewport "+band.getParent().getLayoutBounds());
                                        switched=true;
                                    }
                                    String point=id+" "+src.language+" -> "+next+" step "+(at+1);
                                    require(view.language==next && view.canvas==src.canvas, point+" canvas");
                                    var area=(CodeArea)view.watch.editor.lookup(".code-area");
                                    if (!resumed) {
                                        require(view.watch.editor.highlightedLine()==to && visible(area,to),point+" preview");
                                        if (view.loading || !view.ready()) return;
                                        require(view.player.index()==at && view.player.trace().size()==count
                                                && view.player.frame().op()==op && view.input.equals(src.input),point+" restore");
                                        layoutPlayback(view);
                                        validateState(view,area);
                                        resumed=true;
                                    }
                                    require(view.player.playing() && view.player.speed()==rate,point+" resume");
                                    if (view.player.index()==at) {
                                        require(view.watch.editor.highlightedLine()==to,point+" switched highlight");
                                        return;
                                    }
                                    require(view.player.index()==at+1 && view.player.frame().line()==follow,point+" next move");
                                    layoutPlayback(view);
                                    validateState(view,area);
                                    require(visible(area,follow),point+" following highlight");
                                    view.pause();
                                    stop();
                                    done.complete(String.format(Locale.ROOT,"%s\t%s\t%s\t%.2f\t%d\t%d\t%d\t%d\t%d\tPASS",
                                            id,src.language.label(),next.label(),rate,at+1,from,to,at+2,follow));
                                } catch (Throwable failure) {
                                    stop();
                                    done.completeExceptionally(failure);
                                }
                            }
                        };
                        timer.start();
                        src.toggle();
                        return null;
                    });
                    String row=done.get(60,TimeUnit.SECONDS);
                    require(errors.isEmpty(),errors.toString());
                    writer.write(row+"\n"); writer.flush(); System.out.println(row);
                }
            }
        }
    }

    private static void awaitListing(Callable<Boolean> ready) throws Exception {
        long deadline=System.nanoTime()+TimeUnit.SECONDS.toNanos(40);
        while (!fx(ready)) {
            if (System.nanoTime()>deadline) throw new AssertionError("Listing timed out");
            Thread.sleep(28);
        }
        require(errors.isEmpty(),errors.toString());
    }
    private static Region band(JavaEditor e) {return (Region)e.lookup(".j-execution-slide");}
    private static void listing(StringBuilder rows,JavaEditor e,Language lang,String view,int index,
                                int before,int line,boolean transfer) {
        String where=lang+" "+view+" #"+(index+1);
        require(e.language()==lang && e.highlightedLine()==line && line>0,where+" source");
        require(e.highlightBounds().isPresent() && visible((CodeArea)e.lookup(".code-area"),line),where+" offscreen");
        require(before>0,where+" no prior position");
        if (transfer || line!=before) require(band(e).isVisible(),where+" missing moving frame");
        rows.append(lang.label()).append('\t').append(view).append('\t').append(index+1).append('\t')
                .append(before).append('\t').append(line).append('\t').append(transfer).append("\tPASS\n");
    }

    /** Switch listings before the previous motion finishes, then verify both comparison panes. */
    private static void auditListings(Path target) throws Exception {
        var rows=new StringBuilder("language\tview\tstep\tfrom_line\tto_line\ttransfer\tstatus\n");
        fx(() -> {
            app.setTheme("米色");
            root.setMinSize(0,0);root.setPrefSize(1440,854);root.resize(1440,854);
            layout();return null;
        });
        for (Language lang:Language.values()) {
            fx(() -> {if (app.current().language!=lang) app.switchLanguage(lang);return null;});
            ready("binary",lang);
            fx(() -> {
                var view=app.current();
                var watch=view.watch;
                var editor=watch.editor;
                editor.setWrapText(true);
                view.speed(.75);
                layout();
                for (int pos:new int[]{4,6,8,14,2,4}) {
                    int old=editor.highlightedLine();
                    view.seek(pos);layout();
                    int line=view.player.frame().line();
                    listing(rows,editor,lang,"seek",pos,old,line,false);
                    for (int mode:new int[]{1,0}) {
                        var origin=editor.highlightBounds().orElseThrow();
                        watch.mode.getSelectionModel().select(mode);layout();
                        listing(rows,editor,lang,mode==1?"ACM":"Solution",pos,line,line,true);
                        require(Math.abs(origin.getMinY()-editor.highlightBounds().orElseThrow().getMinY())<1,
                                lang+" changed position on mode change");
                    }
                }
                return null;
            });
            awaitListing(() -> !band(app.current().watch.editor).isVisible());
        }
        fx(() -> {
            app.switchTo(AlgoStudio.ScreenMode.COMPARE);
            app.comparison.choose(0);app.comparison.showSources(true);
            layout();return null;
        });
        awaitListing(() -> app.comparison.ready());
        var pair=Comparison.PAIRS.getFirst();
        for (Language lang:Language.values()) {
            fx(() -> {
                var c=app.comparison;layout();
                int index=c.index();
                int left=c.source(true).highlightedLine(),right=c.source(false).highlightedLine();
                int nextLeft=CppCatalog.sourcePosition(pair.a(),c.result(true),index).line(lang);
                int nextRight=CppCatalog.sourcePosition(pair.b(),c.result(false),index).line(lang);
                require(c.source(true).language()!=lang,lang+" switch precondition");
                app.switchLanguage(lang);layout();
                listing(rows,c.source(true),lang,pair.a(),index,left,nextLeft,true);
                listing(rows,c.source(false),lang,pair.b(),index,right,nextRight,true);
                return null;
            });
            awaitListing(() -> app.comparison.ready());
            fx(() -> {
                var c=app.comparison;
                c.speed(.75);layout();
                int total=25;
                require(Math.min(c.result(true).size(),c.result(false).size())>=total,"comparison size");
                for (int j=0;j<2*total;j++) {
                    int pos=j<total ? j : 2*total-j-1;
                    int left=c.source(true).highlightedLine(),right=c.source(false).highlightedLine();
                    c.seek(pos);layout();
                    listing(rows,c.source(true),lang,pair.a(),pos,left,c.result(true).at(pos).line(),false);
                    listing(rows,c.source(false),lang,pair.b(),pos,right,c.result(false).at(pos).line(),false);
                }
                return null;
            });
            awaitListing(() -> !band(app.comparison.source(true)).isVisible() &&
                    !band(app.comparison.source(false)).isVisible());
        }
        Files.writeString(target,rows);
        System.out.println("Solution, ACM and simultaneous comparison listing checks passed.");
    }

    private static String variableText(Language language, String name, String text) {
        return language==Language.PYTHON && name.startsWith("返回 · ") && "void".equals(text) ? "None" : text;
    }
    // Read the actual controls. Check the change marker relative to the previous
    // teaching event, including when a seek skips the intervening frames.
    private static int inspectVariables(StudyView view, String label) {
        Frame frame=view.player.frame();
        int step=view.player.index();
        var prior=step==0 ? java.util.Map.<String,String>of() : view.player.trace().at(step-1).vars();
        var tab=view.watch.inspector;
        require(tab.getSelectionModel().getSelectedIndex()==0,label+" inspector");
        var pane=(javafx.scene.control.ScrollPane)tab.getTabs().getFirst().getContent();
        var children=((javafx.scene.layout.VBox)pane.getContent()).getChildren();
        if (frame.vars().isEmpty()) {
            require(children.size()==1 && children.getFirst() instanceof Label tip
                    && tip.getText().equals("执行到赋值语句时，这里会显示变量。"),label+" stale rows");
            return 0;
        }
        require(children.size()==frame.vars().size(),label+" variable count");
        int i=0, changes=0;
        for (var entry:frame.vars().entrySet()) {
            String key=entry.getKey();
            var cells=((javafx.scene.layout.HBox)children.get(i++)).getChildren();
            var name=(Label)cells.get(0);
            var value=(Label)cells.get(1);
            var badge=(Label)cells.get(2);
            String expected=variableText(view.language,key,entry.getValue());
            String old=variableText(view.language,key,prior.get(key));
            boolean changed=old!=null && !old.equals(expected);
            require(key.equals(name.getText()) && expected.equals(value.getText()),label+" variable "+key);
            require(badge.isVisible()==changed && value.getStyleClass().contains("gold")==changed,label+" marker "+key);
            if (changed) changes++;
        }
        return changes;
    }

    private static List<Language> replayLanguages() {
        String language=System.getProperty("algostudio.audit.language","");
        return language.isBlank() ? List.of(Language.values()) : List.of(Language.valueOf(language));
    }

    private static void auditSamples(Path target) throws Exception {
        // This check is for step data. Real-time interpolation is measured separately.
        fx(() -> {app.reduced=true; return null;});
        int n=0;
        try (var writer=Files.newBufferedWriter(target)) {
            writer.write("language\tlesson\tsample\tsteps\tvariables\tchanges\tempty_frames\treopened_step\tlines\tstatus\n");
            for (Language lang:replayLanguages()) {
                if (lang!=Language.JAVA) {
                    fx(() -> {app.current().watch.language.getItems().get(lang.ordinal()).fire(); return null;});
                    ready(null,lang);
                }
                int slot=0;
                for (var lesson:Catalog.all()) {
                    String id=lesson.id();
                    int index=slot++;
                    fx(() -> {
                        if (index%12==0) app.setTheme(THEMES[(index/12)%THEMES.length]);
                        app.open(lesson);
                        return null;
                    });
                    ready(id,lang);
                    for (int i=0; i<lesson.examples().size(); i++) {
                        int sample=i+1;
                        var example=lesson.examples().get(i);
                        fx(() -> {
                            StudyView view=app.current();
                            if (sample>1 || view.player.index()!=0 || !view.input.equals(example.input())) {
                                view.runFromStart(example.input());
                            }
                            return null;
                        });
                        ready(id,lang);
                        var view=fx(app::current);
                        String point=lang.label()+" "+id+" sample "+sample;
                        int size=fx(()->{
                            require(view.input.equals(example.input()) && view.player.index()==0,point+" initial input");
                            require(view.player.trace().result().equals(example.expected()),point+" result");
                            view.watch.inspector.getSelectionModel().selectFirst();
                            return view.player.trace().size();
                        });
                        int middle=size/2;
                        var area=fx(()->(CodeArea)view.watch.editor.lookup(".code-area"));
                        var lines=new java.util.StringJoiner(",");
                        class Stats { int variables,changes,empty; }
                        var stats=new Stats();
                        // Return to the event loop during long searches. Inspect every frame, even
                        // when a single sample spans thousands of state changes and variable tables.
                        for(int offset=0;offset<size;offset+=128) {
                            int lo=offset,hi=Math.min(size,lo+128);
                            fx(()->{
                                require(view==app.current()&&!view.loading,point+" current view");
                                for(int at=lo;at<hi;at++){
                                    if(at==middle)view.watch.toggleInspector();
                                    view.seek(at);
                                    if(at==middle)view.watch.toggleInspector();
                                    require(view.player.index()==at,point+" seek "+at);
                                    validateState(view,area);
                                    Frame active=view.player.frame();
                                    lines.add(Integer.toString(view.watch.editor.highlightedLine()));
                                    if(active.vars().isEmpty())stats.empty++;
                                    stats.variables+=active.vars().size();
                                    stats.changes+=inspectVariables(view,point+" step "+(at+1));
                                }
                                return null;
                            });
                        }
                        fx(()->{
                            require(view.player.frame().op()==Op.OUTPUT,point+" final frame");
                            view.seek(middle);
                            validateState(view,area);
                            inspectVariables(view,point+" reverse");
                            return null;
                        });
                        String line=String.format(Locale.ROOT,"%s\t%s\t%d\t%d\t%d\t%d\t%d\t%d\t%s\tPASS",
                                lang.label(),id,sample,size,stats.variables,stats.changes,stats.empty,middle+1,lines);
                        require(errors.isEmpty(),errors.toString());
                        writer.write(line+"\n");
                        if (++n%50==0) System.out.printf("%d samples checked. %s %s%n",n,lang.label(),id);
                    }
                    writer.flush();
                }
            }
        }
        System.out.println("All sample steps checked: "+n);
    }

    /**
     * Play the complete first example of each benchmark at the study speed.
     * Sample the visible frame every pulse until it rejoins the source row.
     */
    private static void auditStudySpeed(Path target) throws Exception {
        try (var writer=Files.newBufferedWriter(target)) {
            writer.write("language\tlesson\ttheme\tlogical_size\tspeed\tstep\tfrom_line\tline\tinterval_ms\tsettle_ms"+
                    "\tfrom_y\tfrom_h\tto_y\tto_h\tintermediate_positions\tstatus\n");
            for (Language lang:Language.values()) {
                if (lang!=Language.JAVA) {
                    fx(() -> {app.current().watch.language.getItems().get(lang.ordinal()).fire();return null;});
                    ready(null,lang);
                }
                int slot=lang.ordinal();
                for (String id:Catalog.STARS) {
                    String theme=THEMES[slot%THEMES.length];
                    int[] size=SIZES[slot++%SIZES.length];
                    String input=Catalog.get(id).examples().getFirst().input();
                    fx(() -> {app.setTheme(theme);app.openWithInput(id,input);return null;});
                    ready(id,lang);
                    StudyView s=fx(app::current);
                    CodeArea area=fx(() -> {
                        require(s.input.equals(input),id+" input");
                        s.watch.editor.setBreakpoints(java.util.Set.of());
                        s.watch.editor.setWrapText(true);
                        s.transport.selectSpeed(.75); s.seek(0);
                        root.setMinSize(0,0);root.setPrefSize(size[0],size[1]);root.resize(size[0],size[1]);
                        layout();
                        return (CodeArea)s.watch.editor.lookup(".code-area");
                    });
                    Thread.sleep(420);
                    int count=fx(() -> s.player.trace().size());
                    var done=new CompletableFuture<String>();
                    fx(() -> {
                        layout();validateState(s,area);
                        var slide=(Region)area.lookup(".j-execution-slide");
                        String point=lang.label()+" "+id;
                        require(slide!=null && !slide.isVisible() && slide.isMouseTransparent(),point+" initial frame");
                        var timer=new AnimationTimer() {
                            final StringBuilder rows=new StringBuilder();
                            int index, from, line=s.player.frame().line(), changes;
                            long entered, previous;
                            double y,h,lastY,lastH;
                            boolean moving;
                            @Override public void handle(long now) {
                                try {
                                    int pos=s.player.index();
                                    int active=s.player.frame().line();
                                    require(s.player.speed()==.75 && s.watch.editor.highlightedLine()==active,point+" state");
                                    if (entered==0) {
                                        entered=now;
                                        require(pos==0 && visible(area,active),point+" first step");
                                    }
                                    if (pos!=index) {
                                        require(!moving && pos==index+1,point+" skipped step "+index);
                                        index=pos;from=line;line=active;
                                        previous=entered;entered=now;
                                        layoutPlayback(s);validateState(s,area);
                                        require(visible(area,line),point+" first layout "+pos);
                                        require(slide.isVisible()==(from!=line),point+" slide activation "+pos);
                                        var start=s.watch.editor.highlightBounds().orElseThrow();
                                        y=lastY=start.getMinY();h=lastH=start.getHeight();changes=0;
                                        moving=true;
                                    }
                                    if (!moving) return;
                                    layoutPlayback(s);
                                    if (slide.isVisible()) {
                                        if (Math.abs(slide.getLayoutY()-lastY)>.05 || Math.abs(slide.getHeight()-lastH)>.05) {
                                            lastY=slide.getLayoutY();lastH=slide.getHeight();changes++;
                                        }
                                        return;
                                    }
                                    var end=s.watch.editor.highlightBounds().orElseThrow();
                                    require(visible(area,line) && area.getParagraphGraphic(line-1).getParent()
                                            instanceof Region row && row.getBackground()!=null,point+" landing "+pos);
                                    if (line!=from) {
                                        require(changes>=2,point+" step "+pos+" no intermediate frame");
                                    }
                                    rows.append(String.format(Locale.ROOT,
                                            "%s\t%s\t%s\t%dx%d\t0.75\t%d\t%d\t%d\t%.1f\t%.1f\t%.2f\t%.2f\t%.2f\t%.2f\t%d\tPASS\n",
                                            lang.label(),id,theme,size[0],size[1],pos+1,from,line,(entered-previous)/1e6,
                                            (now-entered)/1e6,y,h,end.getMinY(),end.getHeight(),changes));
                                    moving=false;
                                    if (pos+1==count) {stop();s.pause();done.complete(rows.toString());}
                                } catch (Throwable e) {stop();s.pause();done.completeExceptionally(e);}
                            }
                        };
                        timer.start();s.toggle();return null;
                    });
                    String lines=done.get(60L+2L*count,TimeUnit.SECONDS);
                    require(lines.lines().count()==count-1 && errors.isEmpty(),id+" trace "+errors);
                    writer.write(lines);writer.flush();
                    System.out.println(lang.label()+" "+id+" "+count+" steps at 0.75x passed");
                }
            }
        }
    }

    private static final String PLAYBACK_HEADER = "language\tlesson\ttheme\tlogical_size\tspeed\tpulses\tvisible_events\twrapped\tline_jumps_gt3\tsame_line\textra_layout_pulses\tduration_ms\tmedian_pulse_gap_ms\tp95_pulse_gap_ms\tmax_pulse_gap_ms\tgaps_gt50_ms\tseeks\tstatus";

    // Preserve theme and logical size even if a standalone lesson has moved into the ranking.
    static int repeatSlot(Language language, String theme, String size) {
        for (int slot=0; slot<THEMES.length*SIZES.length; slot++) {
            int position=slot+language.ordinal();
            int[] dimensions=SIZES[position%SIZES.length];
            if (THEMES[position%THEMES.length].equals(theme) &&
                    (dimensions[0]+"x"+dimensions[1]).equals(size)) return slot;
        }
        throw new IllegalArgumentException("Unknown playback layout: "+theme+" "+size);
    }

    private static void compareReplay(String[] original, String[] observed) {
        String id=original[1];
        require(observed.length==18,id+" incomplete repeat");
        // Wrapped rows reflect platform fonts and available text width, not the logical line sequence.
        for (int column:new int[]{0,1,2,3,4,6,8,9,10,16,17}) {
            require(observed[column].equals(original[column]),id+" different replay column "+column+
                    " ("+original[column]+" vs "+observed[column]+")");
        }
        for (String[] run:List.of(original,observed)) {
            int wrapped=Integer.parseInt(run[7]), events=Integer.parseInt(run[6]);
            require(events>0 && wrapped>=0 && wrapped<=events,id+" invalid wrapped count");
        }
    }

    private static void repeatGaps(Path source, Path target, boolean historical) throws Exception {
        var rows=Files.readAllLines(source);
        require(rows.size()>1 && rows.getFirst().equals(PLAYBACK_HEADER),"expected a complete playback report");
        var seen=new java.util.HashSet<String>();
        int repeated=0;
        try (var writer=Files.newBufferedWriter(target);
             var confirmation=Files.newBufferedWriter(target.resolveSibling("wrap-verification.tsv"))) {
            confirmation.write(PLAYBACK_HEADER+"\n");
            writer.write(PLAYBACK_HEADER+"\n");
            for (String row:rows.subList(1,rows.size())) {
                String[] fields=row.split("\t",-1);
                require(fields.length==18 && fields[17].equals("PASS") && fields[16].equals("9")
                        && fields[10].equals("0") && Double.parseDouble(fields[4])==8,"invalid playback row");
                String id=fields[1];
                require(seen.add(fields[0]+"\t"+id),"duplicate replay "+id);
                Language lang=java.util.Arrays.stream(Language.values()).filter(l->l.label().equals(fields[0]))
                        .findFirst().orElseThrow();
                int slot=repeatSlot(lang,fields[2],fields[3]);
                int gaps=Integer.parseInt(fields[15]);
                require(gaps>=0,"negative gap count");
                if (gaps==0) continue;
                if (fx(() -> app.current().language!=lang)) {
                    fx(() -> {app.current().watch.language.getItems().get(lang.ordinal()).fire();return null;});
                    ready(null,lang);
                }
                String retry=check(lang,slot,id,true);
                String[] observed=retry.split("\t",-1);
                compareReplay(fields,observed);
                if (!observed[7].equals(fields[7])) {
                    // A saved report can come from another machine. Require two identical wrap counts
                    // here, on the current machine. A drift within one local session is still an error.
                    require(historical,id+" same-session wrap drift "+fields[7]+" vs "+observed[7]);
                    String again=check(lang,slot,id,true);
                    String[] verified=again.split("\t",-1);
                    compareReplay(observed,verified);
                    require(verified[7].equals(observed[7]),id+" unstable wrap "+observed[7]+" vs "+verified[7]);
                    confirmation.write(again+"\n");confirmation.flush();
                    System.out.println(lang.label()+" "+id+" wrapped "+fields[7]+" -> "+observed[7]+" confirmed");
                }
                writer.write(retry+"\n");writer.flush();
                require(errors.isEmpty(),errors.toString());
                repeated++;
            }
        }
        System.out.println("Repeated "+repeated+" playbacks with pulse gaps above 50 ms. Report: "+target);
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
            ready(null,Language.JAVA);
            if (args.length==3 && "--repeat-gaps".equals(args[1])) {
                repeatGaps(Path.of(args[2]),target,true);
                return;
            }
            if (args.length > 1 && "--study-speed".equals(args[1])) {
                auditStudySpeed(target);
                return;
            }
            if (args.length > 1 && "--listings".equals(args[1])) {
                auditListings(target);
                return;
            }
            if (args.length > 1 && "--sample-steps".equals(args[1])) {
                auditSamples(target);
                return;
            }
            if (args.length > 1 && "--live-switches".equals(args[1])) {
                auditLiveSwitches(target);
                return;
            }
            if (args.length > 1 && "--speed-changes".equals(args[1])) {
                auditSpeedChanges(target);
                return;
            }
            if (args.length > 1 && "--switches".equals(args[1])) {
                auditSwitches(target);
                return;
            }
            boolean ranked = args.length>1 && "--codetop".equals(args[1]);
            boolean others = args.length>1 && "--other-courses".equals(args[1]);
            boolean fullPlayback = ranked || others;
            require(args.length == 1 || fullPlayback, "unknown playback mode");
            require(TOPICS.length==Player.SPEEDS.size() && CHANGES.length==TOPICS.length, "missing playback speed");
            try (var writer = Files.newBufferedWriter(target)) {
                writer.write((fullPlayback ? PLAYBACK_HEADER : "language\tlesson\ttheme\tlogical_size\tspeed\tpulses\tvisible_events\twrapped\tline_jumps_gt3\tsame_line\textra_layout_pulses\tseeks\tstatus")+"\n");
                List<String> ids;
                if (ranked) {
                    ids = CodeTop.all().stream().flatMap(e->e.methods().stream()).map(CodeTop.Method::id).toList();
                    require(ids.stream().allMatch(id -> CodeTop.forProblem(id).isPresent()), "missing ranked lesson");
                } else if (others) {
                    ids = Catalog.all().stream().map(lesson -> lesson.id())
                            .filter(id -> CodeTop.forProblem(id).isEmpty()).toList();
                } else ids = List.of(TOPICS);
                // Keep the full-list slot so targeted repeats use the identical size, theme
                // and sequence of method-menu choices as the complete replay.
                String selection = System.getProperty("algostudio.audit.ranks", "");
                var selected = new java.util.HashSet<Integer>();
                if (!selection.isEmpty()) {
                    require(ranked, "rank filter needs --codetop");
                    for (String value : selection.split(",", -1)) {
                        int rank = Integer.parseInt(value);
                        require(rank >= 1 && rank <= CodeTop.all().size() && selected.add(rank), "invalid rank "+value);
                    }
                }
                String include = System.getProperty("algostudio.audit.ids", "");
                var scope = new java.util.HashSet<String>();
                if (!include.isEmpty()) {
                    require(ranked && selected.isEmpty(), "select ranks or lesson IDs");
                    for (String value : Files.readAllLines(Path.of(include))) {
                        require(ids.contains(value) && scope.add(value), "unknown or duplicate lesson " + value);
                    }
                    require(!scope.isEmpty(), "empty lesson list");
                }
                for (Language lang:replayLanguages()) {
                    if (lang != Language.JAVA) {
                        fx(() -> {app.current().watch.language.getItems().get(lang.ordinal()).fire();return null;});
                        ready(null,lang);
                    }
                    for (int slot=0;slot<ids.size();slot++) {
                        if (!selected.isEmpty() &&
                            !selected.contains(CodeTop.forProblem(ids.get(slot)).orElseThrow().rank())) continue;
                        if (!scope.isEmpty() && !scope.contains(ids.get(slot))) continue;
                        String row = check(lang,slot,ids.get(slot),fullPlayback);
                        writer.write(row+"\n");writer.flush();System.out.println(row);
                        require(errors.isEmpty(),errors.toString());
                    }
                }
            }
            if (fullPlayback && Boolean.getBoolean("algostudio.audit.repeatGaps")) {
                repeatGaps(target,target.resolveSibling("repeated-playback.tsv"),false);
            }
        } finally {
            if (app!=null) fx(() -> {app.stop();return null;});
            Platform.exit();
        }
        require(errors.isEmpty(),errors.toString());
    }
}
