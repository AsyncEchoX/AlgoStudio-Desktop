package cn.algostudio.desktop;

import cn.algostudio.core.Language;
import cn.algostudio.core.PlaybackRates;
import cn.algostudio.debugger.JavaEditor;
import javafx.animation.AnimationTimer;
import javafx.application.Platform;
import javafx.geometry.Bounds;
import javafx.scene.Scene;
import javafx.scene.control.Label;
import javafx.scene.layout.Region;
import javafx.scene.layout.StackPane;
import javafx.scene.paint.Color;
import org.fxmisc.richtext.CodeArea;

import java.nio.file.Files;
import java.nio.file.Path;
import java.util.List;
import java.util.Locale;
import java.util.concurrent.*;
import java.util.stream.Collectors;
import java.util.stream.IntStream;

/** Real JavaFX pulses in a separate, focus-free scene. No simulated clock. */
public final class SlideAudit {
    private static final ConcurrentLinkedQueue<Throwable> errors = new ConcurrentLinkedQueue<>();
    private static <T> T fx(Callable<T> action) throws Exception {
        FutureTask<T> task=new FutureTask<>(action);
        Platform.runLater(task);
        return task.get(12,TimeUnit.SECONDS);
    }
    private static void check(boolean ok,String point) {
        if (!ok) throw new AssertionError(point);
    }
    private static final class Fixture {
        final JavaEditor editor=new JavaEditor();
        final StackPane root=new StackPane(editor);
        final Language language;
        final String theme;
        final Region band;
        final CodeArea area;
        Fixture(Language language,String theme) {
            this.language=language;
            this.theme=theme;
            editor.setLanguage(language);
            editor.setLight(!theme.equals("黑色"));
            if (theme.equals("米色")) root.getStyleClass().add("beige");
            editor.setEditable(false);
            editor.setWrapText(true);
            editor.setFontSize(15);
            String code=IntStream.rangeClosed(1,60).mapToObj(i -> {
                String body=(language==Language.PYTHON ? "value = "+i : "int value"+i+" = "+i+";");
                String note=language==Language.PYTHON ? "  # " : "  // ";
                return "    "+body+(i==9 ? note+"检查折行的语句".repeat(13) : "");
            }).collect(Collectors.joining("\n"));
            editor.setCode(code);
            new Scene(root,602,470);
            area=(CodeArea)editor.lookup(".code-area");
            band=(Region)area.lookup(".j-execution-slide");
            editor.highlight(4);
            layout();
            check(!band.isVisible() && band.isMouseTransparent() && !band.isManaged(),"first frame");
            verifyPixels(position(4));
        }
        void layout() {root.applyCss();root.layout();root.layout();}
        Bounds position(int line) {
            var label=area.getParagraphGraphic(line-1);
            check(label instanceof Label && label.getParent() instanceof Region, "row missing "+line);
            var row=label.getParent();
            return area.sceneToLocal(row.localToScene(row.getLayoutBounds()));
        }
        void verifyPixels(Bounds box) {
            // Sample inside the gutter, away from line numbers and code. The active
            // rectangle must be present in the actual rendered image in each theme.
            var image=area.snapshot(null,null);
            int x=12, y=(int)Math.round(box.getCenterY());
            Color color=Color.web(switch(theme) {
                case "白色" -> "#e2f2ff";
                case "米色" -> "#dfeeed";
                default -> "#1b3347";
            });
            var reader=image.getPixelReader();
            check(color.equals(reader.getColor(x,y)),theme+" frame not rendered at "+y+" "+reader.getColor(x,y));
            check(color.equals(reader.getColor((int)area.getWidth()-13,y)),theme+" right edge");
            int start=Math.max(0,(int)box.getMinY()-2);
            int end=Math.min((int)area.getHeight(),(int)box.getMaxY()+2);
            for (int i=0;i<image.getHeight();i++) {
                if (i<start || i>=end) check(!color.equals(reader.getColor(x,i)),theme+" duplicate highlight");
            }
        }
        CompletableFuture<String> move(String kind,int line,double speed) {
            int before=editor.highlightedLine();
            String point=language+" "+theme+" "+kind+" L"+before+" -> "+line+" "+speed;
            var result=new CompletableFuture<String>();
            var origin=position(before);
            editor.highlight(line,1050/speed);
            layout();
            check(band.isVisible() && Math.abs(band.getLayoutY()-origin.getMinY())<1,point+" origin");
            check(editor.highlightedLine()==line && editor.currentLine()==line,point+" semantic line");
            check(area.getParagraph(line-1).getParagraphStyle().contains("j-active"),point+" active style");
            var dest=position(line);
            double distance=dest.getMinY()-origin.getMinY();
            check(Math.abs(distance)>5,point+" distance");
            if (line==9) check(dest.getHeight() > origin.getHeight()*1.5,point+" wrap");
            var timer=new AnimationTimer() {
                long initial;
                boolean checked;
                double last, previousY=origin.getMinY();
                int positions;
                @Override public void handle(long now) {
                    try {
                        if (initial==0) initial=now;
                        layout();
                        var target=(Region)area.getParagraphGraphic(line-1).getParent();
                        var current=position(line);
                        check(editor.highlightedLine()==line && editor.currentLine()==line,point+" target moved");
                        if (band.isVisible()) {
                            check(target.getBackground()==null,point+" duplicate target");
                            double y=band.getLayoutY();
                            double phase=(y-origin.getMinY())/(current.getMinY()-origin.getMinY());
                            check((y-previousY)*Math.signum(distance)>=-.5,point+" changed direction at "+previousY+" -> "+y);
                            previousY=y;
                            check(phase>=last-.002 && phase<=1.002,point+" reversal "+phase+" after "+last);
                            double h=origin.getHeight()+(current.getHeight()-origin.getHeight())*phase;
                            check(Math.abs(band.getHeight()-h)<1,point+" band height");
                            if (phase>last+.0001 && phase<.9999) positions++;
                            last=phase;
                            if (speed==.75 && !checked && phase>.2 && phase<.85) {
                                verifyPixels(band.getBoundsInParent());
                                checked=true;
                            }
                            return;
                        }
                        stop();
                        check(target.getBackground()!=null && positions>=2,point+" distinct positions "+positions);
                        check(speed!=.75 || checked,point+" missing rendered transition");
                        var end=editor.highlightBounds().orElseThrow();
                        check(Math.abs(end.getMinY()-current.getMinY())<.51,point+" landing");
                        if (kind.startsWith("edge-")) {
                            check(Math.abs(dest.getMinY()-end.getMinY())>=8,point+" did not scroll");
                        }
                        editor.highlight(line);
                        layout();
                        check(!band.isVisible(),point+" repeated line");
                        double elapsed=(now-initial)/1e6;
                        result.complete(String.format(Locale.ROOT,"%s\t%s\t%s\t%.2f\t%d\t%d\t%.2f\t%.2f\t%d\t%.1f\t%b\tPASS",
                                language.label(),theme,kind,speed,before,line,origin.getMinY(),end.getMinY(),positions,elapsed,checked));
                    } catch (Throwable t) {stop();result.completeExceptionally(t);}
                }
            };
            timer.start();
            return result;
        }
        int edge(boolean bottom) {
            if (bottom) {
                editor.setReduced(true);
                editor.highlight(36);
                layout();
                area.showParagraphAtCenter(35);
                layout();
                editor.setReduced(false);
            }
            int index=bottom ? area.getVisibleParagraphs().size()-2 : 1;
            return area.visibleParToAllParIndex(index)+1;
        }
        void close() {
            editor.highlight(7);
            layout();
            check(band.isVisible(),"final move");
            editor.setReduced(true);
            check(!band.isVisible(),"reduce motion during slide");
            editor.highlight(5);
            layout();
            check(!band.isVisible() && editor.currentLine()==5,"reduced motion");
            verifyPixels(position(5));
            root.getChildren().clear();
        }
    }
    private static String run(Fixture f,String kind,int line,double speed) throws Exception {
        String row=fx(() -> f.move(kind,line,speed)).get(8,TimeUnit.SECONDS);
        check(errors.isEmpty(),errors.toString());
        return row+"\n";
    }
    public static void main(String[] args) throws Exception {
        Platform.startup(() -> {
            Platform.setImplicitExit(false);
            Thread.currentThread().setUncaughtExceptionHandler((t,e) -> errors.add(e));
        });
        try (var writer=Files.newBufferedWriter(Path.of(args[0]))) {
            writer.write("language\ttheme\tkind\tspeed\tfrom\tto\tfrom_y\tto_y\tintermediate_positions\telapsed_ms\tpixel_check\tstatus\n");
            for (Language language:Language.values()) {
                for (String theme:List.of("黑色","白色","米色")) {
                    var f=fx(() -> new Fixture(language,theme));
                    for (double speed:PlaybackRates.VALUES) {
                        writer.write(run(f,"adjacent",5,speed));
                        writer.write(run(f,"reverse",4,speed));
                    }
                    writer.write(run(f,"wrap",9,.75));
                    writer.write(run(f,"unwrap",4,.75));
                    writer.write(run(f,"forward-page",36,.75));
                    writer.write(run(f,"back-page",4,.75));
                    writer.write(run(f,"edge-bottom",fx(() -> f.edge(true)),.75));
                    writer.write(run(f,"edge-top",fx(() -> f.edge(false)),.75));
                    fx(() -> {f.close();return null;});
                    writer.flush();
                    System.out.println("Slide checks passed "+language+" "+theme);
                }
            }
            check(errors.isEmpty(),errors.toString());
        } finally {Platform.exit();}
    }
}
