package cn.algostudio.debugger;

import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.List;
import java.util.Locale;
import java.util.Queue;
import java.util.Set;
import java.util.concurrent.CompletableFuture;
import java.util.concurrent.ConcurrentLinkedQueue;
import java.util.concurrent.TimeUnit;
import java.util.stream.Collectors;
import java.util.stream.IntStream;
import javafx.animation.AnimationTimer;
import javafx.application.Platform;
import javafx.event.EventType;
import javafx.scene.Scene;
import javafx.scene.layout.Region;
import javafx.scene.layout.StackPane;
import javafx.scene.input.MouseButton;
import javafx.scene.input.MouseEvent;
import javafx.stage.Screen;
import javafx.stage.Stage;
import javafx.geometry.Bounds;
import org.fxmisc.richtext.CodeArea;
import cn.algostudio.core.Language;

/**
 * Rapid forward / backward gestures during playback. Uses a non-showing stage so
 * RichTextFX has screen coordinates for drags. All copies go to an in-memory list.
 */
public final class RapidStepAudit {
    static void check(boolean condition, String trouble) {
        if (!condition) throw new AssertionError(trouble);
    }
    static void drag(CodeArea area, EventType<MouseEvent> type, double x, double y) {
        area.fireEvent(new MouseEvent(type, x, y, x, y, MouseButton.PRIMARY, 1, false, false, false, false,
            type != MouseEvent.MOUSE_RELEASED, false, false, false, false, false, null));
    }
    static final Queue<Throwable> errors = new ConcurrentLinkedQueue<>();
    static class Batch extends AnimationTimer {
        final List<String> copy = new ArrayList<>();
        final JavaEditor editor = new JavaEditor(copy::add);
        final StackPane root = new StackPane(editor);
        final Stage stage = new Stage();
        final CodeArea area;
        final Region band;
        final String id, src, label, palette;
        final double scale;
        final int pixels;
        final CompletableFuture<String> result;
        final int[] sequence = {8, 5, 6, 5, 7, 3, 14, 4, 23, 4, 7, 9, 7, 10, 5, 8, 7, 5};
        final Set<Integer> stops = Set.of(2,7,9,14,28);
        String selected="";
        int ticks, moves, interrupts, copies, landed, step, rounds;
        static final double[] SPEEDS = {.5, .75, 1, 8};
        double maxOffset;
        Batch(Language lang, int theme, CompletableFuture<String> r) {
            result = r;
            label = lang.label();
            palette = List.of("黑色", "白色", "米色").get(theme);
            scale = Screen.getPrimary().getOutputScaleX();
            pixels = new int[]{13,17,21}[theme];
            id = label+" "+palette+" "+scale;
            check(Math.abs(scale-Double.parseDouble(System.getProperty("glass.win.uiScale")))<.005, id+" wrong scale");
            editor.setLanguage(lang);
            editor.setLight(theme!=0);
            if (theme==2) root.getStyleClass().add("beige");
            editor.setFontSize(pixels);
            editor.setWrapText(true);
            editor.setEditable(false);
            src = IntStream.rangeClosed(1,44).mapToObj(k->{
                var expr=lang==Language.PYTHON?"count"+k+" = "+k:"int count"+k+" = "+k+";";
                return "   "+expr+(k==7||k==10 ? (lang==Language.PYTHON?" # ":" // ")+"链表头插，检查新节点的指向。".repeat(4):"");
            }).collect(Collectors.joining("\n"));
            editor.setCode(src);
            editor.setBreakpoints(stops);
            stage.setX(100);stage.setY(100);
            stage.setScene(new Scene(root,520,385));
            area = (CodeArea)editor.lookup(".code-area");
            band = (Region)area.lookup(".j-execution-slide");
            editor.highlight(4);
            layout();
            check(!band.isVisible() && band.isMouseTransparent(),id+" entrance");
        }
        Bounds row(int line) {
            var node=area.getParagraphGraphic(line-1).getParent();
            return area.sceneToLocal(node.localToScene(node.getLayoutBounds()));
        }
        void layout() {root.applyCss();root.layout();root.layout();}
        void invariant() {
            check(editor.getCode().equals(src) && editor.breakpoints().equals(stops),id+" modified");
            check(area.getSelectedText().equals(selected),id+" lost selection "+step);
        }
        // Begin the next step between mouse down and the first drag event.
        void select() {
            editor.setReduced(true);
            editor.highlight(1);
            layout();
            editor.setReduced(false);
            editor.highlight(3);
            layout();
            check(band.isVisible(),id+" move before selecting");
            var x=area.getParagraphGraphic(0).getLayoutBounds().getWidth()+7;
            double y=row(1).getCenterY(), y2=row(2).getCenterY();
            drag(area,MouseEvent.MOUSE_PRESSED,x,y);
            check(!band.isVisible(),id+" did not stop while dragging");
            editor.highlight(26);
            layout();
            check(!band.isVisible() && area.allParToVisibleParIndex(0).isPresent(),id+" press to drag");
            drag(area,MouseEvent.DRAG_DETECTED,x+4,y);
            drag(area,MouseEvent.MOUSE_DRAGGED,260,y2);
            drag(area,MouseEvent.MOUSE_RELEASED,260,y2);
            selected=area.getSelectedText();
            check(selected.contains("\n")&&selected.contains("count2"),id+" starting selection");
            editor.setReduced(true);
            editor.highlight(4);
            layout();
            editor.setReduced(false);
        }
        void next() {
            int target=sequence[step];
            double period=1050 / SPEEDS[rounds];
            var before=editor.highlightBounds().orElseThrow();
            boolean other=band.isVisible();
            editor.highlight(target,period);
            layout();
            check(editor.highlightedLine()==target,id+" target");
            check(band.isVisible(),id+" missing motion "+step);
            double offset = Math.max(Math.abs(band.getLayoutY()-before.getMinY()),
                    Math.abs(before.getHeight()-band.getHeight()));
            check(offset<.51,id+" offset "+offset+" "+step);
            maxOffset=Math.max(maxOffset,offset);
            if (other) interrupts++;
            if (step%3==0 && !selected.isEmpty()) {
                area.getContextMenu().getItems().getFirst().fire();
                check(copy.getLast().equals(selected),id+" copy mismatch");
                copies++;
            }
            check(area.getParagraph(target-1).getParagraphStyle().contains("j-active"),id+" missing active");
            if (selected.isEmpty()) check(editor.currentLine()==target,id+" caret");
            invariant();
            moves++;step++;
        }
        void end() {
            check(interrupts>=50 && copies==18 && moves==72 && landed==4,id+" totals "+interrupts+" "+copies);
            editor.highlight(6);
            layout();
            check(band.isVisible(),id+" final transition");
            editor.setReduced(true);
            layout();
            check(!band.isVisible(),id+" reduce motion");
            editor.highlight(15);
            layout();
            check(!band.isVisible()&&editor.highlightedLine()==15,id+" reduce motion away");
            invariant();
            editor.setReduced(false);
            editor.highlight(9);
            layout();
            editor.error(6,3);
            layout();
            check(!band.isVisible()&&editor.highlightedLine()==0,id+" diagnostic");
            editor.highlight(4);
            layout();
            editor.highlight(9);
            layout();
            check(band.isVisible(),id+" closing");
            root.getChildren().clear();
            check(!band.isVisible(),id+" detached");
            stop();stage.close();
            result.complete(String.format(Locale.ROOT,"%s\t%s\t%.2f\t%d\t%d\t%d\t%d\t%d\t%.3f\tPASS",
                    label,palette,scale,pixels,moves,interrupts,copies,landed,maxOffset));
        }
        @Override public void handle(long now) {
            try {
                ticks++;
                layout();
                if (ticks>1200) throw new AssertionError("timed out "+id);
                if (ticks<3) return;
                if (step==sequence.length) {
                    if (band.isVisible()) return;
                    var box=editor.highlightBounds().orElseThrow();
                    var active=row(editor.highlightedLine());
                    check(Math.abs(box.getMinY()-active.getMinY())<.51,id+" destination");
                    invariant();landed++;
                    if (++rounds==SPEEDS.length) {end();return;}
                    step=0;
                    if (rounds==1) select();
                }
                // Never queue up a delay. The next command arrives every third real pulse.
                if (ticks%3==0) next();
            } catch(Throwable t) {stop();stage.close();result.completeExceptionally(t);}
        }
    }
    public static void main(String[] args) throws Exception {
        Platform.startup(()->{
            Platform.setImplicitExit(false);
            Thread.currentThread().setUncaughtExceptionHandler((t,e)->errors.add(e));
        });
        try (var out=Files.newBufferedWriter(Path.of(args[0]))) {
            out.write("language\ttheme\tscale\tfont_px\tmoves\tretargeted\tcopies\tlandings\tmax_start_offset\tstatus\n");
            for (var language:Language.values()) for (int j=0;j<3;j++) {
                int theme=j;
                var r=new CompletableFuture<String>();
                Platform.runLater(()->{try{new Batch(language,theme,r).start();}catch(Throwable t){r.completeExceptionally(t);}});
                String row=r.get(45,TimeUnit.SECONDS);
                out.write(row+"\n");
                out.flush();
                System.out.println(row);
                check(errors.isEmpty(),errors.toString());
            }
        } finally {Platform.exit();}
    }
}
