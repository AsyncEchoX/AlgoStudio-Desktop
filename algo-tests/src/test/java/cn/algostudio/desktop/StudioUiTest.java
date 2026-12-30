package cn.algostudio.desktop;

import cn.algostudio.core.*;
import cn.algostudio.library.Catalog;
import cn.algostudio.library.Question;
import cn.algostudio.library.CodeTopFrequency;
import cn.algostudio.library.CodeTop;
import cn.algostudio.storage.Store;
import javafx.application.Platform;
import javafx.scene.*;
import javafx.scene.control.*;
import javafx.scene.image.*;
import javafx.scene.input.*;
import javafx.scene.layout.Region;
import javafx.scene.transform.Scale;
import javafx.stage.Stage;
import org.junit.jupiter.api.*;
import org.junit.jupiter.api.io.TempDir;
import java.awt.image.BufferedImage;
import java.nio.file.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.function.*;
import javax.imageio.ImageIO;
import static org.junit.jupiter.api.Assertions.*;

/** Native controls, actual CSS / font / Canvas paths, with an isolated profile and no desktop input injection. */
@TestInstance(TestInstance.Lifecycle.PER_CLASS)
@TestMethodOrder(MethodOrderer.OrderAnnotation.class)
public class StudioUiTest {
    private AlgoStudio app;
    private Stage stage;
    private final Queue<Throwable> errors=new ConcurrentLinkedQueue<>();
    private Path folder;
    private static final boolean capture=Boolean.getBoolean("algostudio.capture");
    private static final boolean nativeEnabled=System.getProperty("algostudio.cpp.runner")!=null;
    private static final List<Language> languages=nativeEnabled?List.of(Language.values()):List.of(Language.JAVA);
    @TempDir Path testDir;
    private <T> T fx(Callable<T> action)throws Exception{
        FutureTask<T> f=new FutureTask<>(action);Platform.runLater(f);
        return f.get(30,TimeUnit.SECONDS);
    }
    private void ui(Runnable action)throws Exception{fx(()->{action.run();return null;});}
    private void until(BooleanSupplier ok)throws Exception{
        long until=System.nanoTime()+TimeUnit.SECONDS.toNanos(20);
        while(!fx(ok::getAsBoolean)){
            if(System.nanoTime()>until)fail("等待原生界面超时。"+errors);
            Thread.sleep(25);
        }
    }
    @BeforeAll void start()throws Exception{
        System.setProperty("algostudio.home",Files.createTempDirectory("algostudio-uitest-").toString());
        folder=Path.of(System.getProperty("screens","build/screens"));
        Files.createDirectories(folder);
        var live=new CountDownLatch(1);
        Platform.startup(()->{
            Platform.setImplicitExit(false);
            Thread.currentThread().setUncaughtExceptionHandler((t,e)->{errors.add(e);e.printStackTrace();});
            live.countDown();
        });
        assertTrue(live.await(15,TimeUnit.SECONDS));
        app=fx(AlgoStudio::new);app.init();
        ui(()->{
            stage=new Stage();
            app.create(stage,false);app.reduced=true;app.current().applyTheme();
        });
        until(()->app.current().ready());
    }
    private void layout(double w,double h){
        var root=(Region)stage.getScene().getRoot();
        root.setMinSize(0,0);root.setPrefSize(w,h);root.resize(w,h);
        root.applyCss();root.layout();root.layout();
    }
    // This Stage stays hidden. CSS/layout alone leaves detached nodes in JavaFX
    // Parent.removed until a render synchronizes the scene graph. Flush a small
    // crop at test boundaries and while navigating many independent problems.
    @AfterEach void syncScene()throws Exception{
        ui(()->{
            var params=new SnapshotParameters();
            params.setViewport(new javafx.geometry.Rectangle2D(0,0,1,1));
            stage.getScene().getRoot().snapshot(params,new WritableImage(1,1));
        });
    }
    private void shot(String file,int w,int h,double scale)throws Exception{
        ui(()->layout(w/scale,h/scale));
        Thread.sleep(130);
        var out=fx(()->{
            var root=(Region)stage.getScene().getRoot();
            layout(w/scale,h/scale);
            SnapshotParameters params=new SnapshotParameters();
            params.setTransform(new Scale(scale,scale));params.setViewport(new javafx.geometry.Rectangle2D(0,0,w,h));
            var image=root.snapshot(params,new WritableImage(w,h));
            int[] data=new int[w*h];
            image.getPixelReader().getPixels(0,0,w,h,PixelFormat.getIntArgbInstance(),data,0,w);
            return data;
        });
        assertTrue(Arrays.stream(out).distinct().limit(300).count()>170,file);
        if(capture){
            BufferedImage bitmap=new BufferedImage(w,h,BufferedImage.TYPE_INT_ARGB);
            bitmap.setRGB(0,0,w,h,out,0,w);
            ImageIO.write(bitmap,"png",folder.resolve(file+".png").toFile());
        }
    }
    private void open(String id)throws Exception{
        ui(()->app.open(Catalog.get(id)));
        until(()->app.current().ready()&&!app.current().loading);
        assertEquals(id,fx(()->app.current().lesson.id()));
    }
    @Test @Order(1) void initial()throws Exception {
        open("binary");
        assertEquals("1",fx(()->app.current().player.trace().result()));
        shot("start",1366,768,1);
        ui(()->app.current().seek(2));
        shot("binary",1440,900,1);
        assertEquals(3,fx(()->app.current().player.frame().board().lanes().getFirst().pointers().get("mid")));
        ui(()->{app.current().transport.play.fire();app.current().transport.play.fire();});
        assertFalse(fx(()->app.current().player.playing()));
        ui(()->app.current().runInput("5 6 7\n7"));
        until(()->!app.current().loading);assertEquals("2",fx(()->app.current().player.trace().result()));
        ui(()->app.current().runInput("3 2\n2"));
        until(()->!app.current().loading);
        assertEquals("2",fx(()->app.current().player.trace().result()));
        ui(()->app.current().reset());
        until(()->!app.current().loading);
    }
    @Test @Order(2) void benchmarks()throws Exception{
        for(String id:Catalog.STARS){
            open(id);
            ui(()->{
                var s=app.current();s.applyTheme();
                Trace t=s.player.trace();
                int k=switch(id){
                    case "binary"->2;
                    case "daily"->Math.min(28,t.size()-2);
                    case "rob"->Math.min(10,t.size()-2);
                    case "dijkstra"->Math.min(20,t.size()-2);
                    default->t.size()/2;
                };
                s.seek(k);
                assertEquals(t.at(k).line(),s.watch.editor.highlightedLine());
                assertEquals(t.at(k).explanation(),s.explanation.getText());
                assertEquals(t.at(k).number(),s.player.index()+1);
                if(id.equals("combine")||id.equals("preorder"))s.watch.inspector.getSelectionModel().select(1);
            });
            shot(id+"-desktop",1440,900,1);
            ui(()->{
                var s=app.current();s.seek(Integer.MAX_VALUE);
                assertEquals(s.lesson.examples().getFirst().expected(),s.player.trace().result());
                s.seek(0);s.step();s.seek(0);assertEquals(1,s.player.frame().number());
            });
        }
    }
    @Test @Order(3) void themesAndScale()throws Exception{
        open("binary");ui(()->app.current().seek(2));
        shot("small-125",1366,768,1.25);shot("small-150",1366,768,1.5);
        ui(()->app.toggleTheme());
        shot("light-1080",1920,1080,1.25);shot("light-1440",2560,1440,1.5);
        ui(()->{app.current().pages.getSelectionModel().select(StudyView.GUIDE);});
        shot("guide",1366,768,1);
        ui(()->{app.setTheme("米色");assertTrue(app.beige);assertTrue(app.light);
            assertEquals("米色",app.store.get("prefs","theme"));app.current().pages.getSelectionModel().selectFirst();});
        shot("beige",1440,900,1);
        ui(()->app.current().pages.getSelectionModel().select(StudyView.PERSONAL));
        shot("notes",1366,768,1);
        ui(()->{app.toggleTheme();app.current().pages.getSelectionModel().selectFirst();});
    }
    @Test @Order(4) void modes()throws Exception{
        open("jump2");ui(()->{
            StudyView s=app.current();s.mode("预测模式");
            for(int i=0;i<12&&s.player.question()==null;i++)s.step();
            assertNotNull(s.player.question());
        });
        shot("prediction",1366,768,1);
        ui(()->{app.current().mode("演示模式");app.current().mode("默写模式");});
        shot("writing",1366,768,1);
        ui(()->{app.current().returnDemo();app.switchTo(AlgoStudio.ScreenMode.PLAN);});
        shot("planner",1366,768,1);
        ui(()->app.switchTo(AlgoStudio.ScreenMode.COMPARE));
        Thread.sleep(220);shot("compare",1366,768,1);
        ui(()->app.switchTo(AlgoStudio.ScreenMode.LAB));
        shot("lab",1366,768,1);
        ui(()->app.switchTo(AlgoStudio.ScreenMode.LEARN));
        assertTrue(errors.isEmpty(),errors.toString());
    }
    @Test @Order(5) void continuousPulseAndBackwardSync()throws Exception{
        open("quick");
        for(Language language:languages){
            switchToSource(language);
            auditPulses(language);
        }
        switchToSource(Language.JAVA);
    }
    private void auditPulses(Language language)throws Exception{
        record Sample(long time,int position,int highlighted,double progress,boolean animating){}
        var samples=new ArrayList<Sample>();
        var meter=new javafx.animation.AnimationTimer(){
            @Override public void handle(long now){
                var s=app.current();
                samples.add(new Sample(now,s.player.index(),s.watch.editor.highlightedLine(),s.canvas.transitionProgress(),s.canvas.isAnimating()));
            }
        };
        ui(()->{
            var s=app.current();app.reduced=false;s.applyTheme();s.watch.inspector.getSelectionModel().selectFirst();
            s.watch.editor.setBreakpoints(Set.of());layout(1366,768);s.seek(0);s.transport.selectSpeed(4);s.speed(4);
            meter.start();s.toggle();
        });
        until(()->app.current().player.index()>=5);
        ui(()->{app.current().transport.selectSpeed(8);app.current().speed(8);});
        until(()->app.current().player.index()>=21||!app.current().player.playing());
        ui(()->{app.current().pause();meter.stop();});
        var trace=fx(()->app.current().player.trace());
        assertTrue(samples.size()>21,"真实 JavaFX 脉冲未捕获");
        int last=0;boolean tween=false;Set<Integer> interpolated=new HashSet<>();
        var delta=new ArrayList<Double>();
        for(int i=0;i<samples.size();i++){
            var m=samples.get(i);
            assertTrue(m.position()>=last&&m.position()<=last+1,"自动播放不能跳过算法事件");
            assertEquals(trace.at(m.position()).line(),m.highlighted(),"代码行滞后于画布事件");
            if(m.animating()&&m.progress()>0&&m.progress()<1){tween=true;interpolated.add(m.position());}
            if(i>0)delta.add((m.time()-samples.get(i-1).time())/1e6);
            last=m.position();
        }
        assertTrue(tween);assertTrue(interpolated.size()>=3);
        Collections.sort(delta);
        String report=String.format(Locale.ROOT,"pulse samples=%d moves=%d intermediateSteps=%d medianMs=%.2f p95Ms=%.2f maxMs=%.2f%n",
                samples.size(),last,interpolated.size(),delta.get(delta.size()/2),delta.get(delta.size()*95/100),delta.getLast());
        System.out.print(language.display()+" "+report);
        String prefix=switch(language){case JAVA->"";case CPP->"cpp-";case PYTHON->"python-";};
        if(capture)Files.writeString(folder.resolve(prefix+"pulses.txt"),report);
        ui(()->{
            var s=app.current();int pos=s.player.index();s.seek(pos-1);
            assertEquals(trace.at(pos-1).line(),s.watch.editor.highlightedLine());
            assertEquals(trace.at(pos-1).explanation(),s.explanation.getText());
            s.transport.selectSpeed(1);s.speed(1);app.reduced=true;s.applyTheme();
            s.watch.editor.setBreakpoints(Set.of(trace.at(pos).line()));s.nextBreakpoint();
            assertEquals(pos,s.player.index());assertFalse(s.player.playing());
            s.watch.editor.setBreakpoints(Set.of());s.nextBreakpoint();
            assertEquals(trace.size()-1,s.player.index());
        });
    }
    @Test @Order(6) void everyBenchmarkEventMatchesEditorAndExplanation() throws Exception {
        for(String id:Catalog.STARS){
            open(id);ui(()->{
                var s=app.current();s.applyTheme();s.watch.inspector.getSelectionModel().selectFirst();
                Trace trace=s.player.trace();
                for(int i=0;i<trace.size();i++){
                    s.seek(i);Frame f=trace.at(i);
                    assertEquals(f.line(),s.watch.editor.highlightedLine(),id+" L"+f.line());
                    assertEquals(f.explanation(),s.explanation.getText());
                    assertEquals(f.op().label,s.action.getText());
                    assertEquals(f.number()+" / "+trace.size(),s.transport.counter.getText());
                    assertEquals(i,(int)s.transport.line.getValue());
                }
                s.seek(0);
            });
        }
    }
    @Test @Order(7) void dualLanguage()throws Exception{
        Assumptions.assumeTrue(System.getProperty("algostudio.cpp.runner")!=null);
        open("binary");
        ui(()->{
            var s=app.current();s.seek(3);s.watch.editor.setBreakpoints(Set.of(8));
            s.watch.mode.getSelectionModel().select(1);s.watch.language.getItems().get(1).fire();assertEquals(Language.CPP,app.language);
        });
        until(()->app.current().ready()&&!app.current().loading);
        ui(()->{
            var s=app.current();
            assertTrue(s.cpp);assertTrue(s.watch.editor.isCpp());assertEquals(3,s.player.index());
            assertEquals("C++",s.watch.language.getText());assertTrue(s.watch.mode.getValue().startsWith("ACM"));
            assertTrue(s.watch.editor.getCode().contains("int main()"));s.watch.mode.getSelectionModel().selectFirst();
            assertEquals(s.player.frame().line(),s.watch.editor.highlightedLine());
            assertEquals("1",s.player.trace().result());assertTrue(s.watch.editor.breakpoints().isEmpty());
            s.mode("默写模式");s.practice.editor.setCode(s.lesson.acm());s.practice.run();
        });
        until(()->!app.current().practice.running());
        ui(()->{
            assertEquals(1,app.store.number("solvedByLanguage","binary.cpp",0));
            app.current().returnDemo();
        });
        shot("cpp-binary",1440,900,1);
        everyBenchmarkEventMatchesEditorAndExplanation();
        open("combine");
        ui(()->{var s=app.current();s.seek(13);s.watch.inspector.getSelectionModel().select(1);app.setTheme("米色");});
        shot("cpp-combine",1600,960,1);
        ui(()->{app.switchTo(AlgoStudio.ScreenMode.LAB);assertTrue(app.lab.isCpp());
            app.lab.open("int main() { return 0; }");app.lab.setStdin("C++ input");app.saveAll();
            app.switchLanguage(false);assertFalse(app.lab.isCpp());assertTrue(app.lab.editor().getCode().contains("class Main"));
            app.switchTo(AlgoStudio.ScreenMode.LEARN);app.setTheme("黑色");});
        open("binary");
        ui(()->{var s=app.current();assertFalse(s.cpp);assertEquals(Set.of(8),s.watch.editor.breakpoints());
            s.mode("默写模式");assertFalse(s.practice.editor.isCpp());assertFalse(s.practice.editor.getCode().contains("#include"));
            s.practice.editor.setCode(s.lesson.acm());s.practice.run();});
        until(()->!app.current().practice.running());
        ui(()->{
            assertEquals(1,app.store.number("solvedByLanguage","binary",0));assertEquals(2,app.store.number("solved","binary",0));
            app.switchLanguage(true);
        });
        until(()->app.current().writing());
        ui(()->{assertTrue(app.current().practice.editor.getCode().contains("#include"));
            assertEquals("C++ input",app.lab.stdin());assertEquals("int main() { return 0; }",app.lab.editor().getCode());
            app.current().returnDemo();app.switchLanguage(false);});
        until(()->app.current().ready());
    }
    @Test @Order(8) void quickEditingAndIncrementalCommands()throws Exception{
        open("binary");ui(()->{
            var s=app.current();s.dock.data.setText("1 3 3 5 8");s.dock.other.setText("5");s.dock.run.fire();
        });
        until(()->!app.current().loading);
        ui(()->{var s=app.current();assertTrue(s.player.playing());s.pause();assertEquals("3",s.player.trace().result());
            layout(1366,768);Button l=(Button)s.lookup("#leetcode");assertNotNull(l);assertTrue(l.getTooltip().getText().contains("binary-search"));
            s.dock.random();});
        until(()->!app.current().loading);
        ui(()->{var s=app.current();s.pause();assertFalse(s.input.isBlank());assertEquals(s.input,s.dock.proposed());});
        open("list-editor");
        ui(()->{
            var s=app.current();s.speed(1);s.dock.data.setText("10 20 30");s.dock.run.fire();
        });
        until(()->!app.current().loading);
        ui(()->{var s=app.current();s.pause();assertEquals("[10, 20, 30]",s.player.trace().result());
            s.dock.action.getSelectionModel().select(3);s.dock.data.setText("1 42");s.dock.run.fire();});
        until(()->!app.current().loading);
        ui(()->{var s=app.current();s.pause();assertEquals("[10, 42, 20, 30]",s.player.trace().result());
            assertEquals(Op.COMMAND,s.player.frame().op());s.step();s.step();s.step();s.step();
            assertEquals(s.player.frame().line(),s.watch.editor.highlightedLine());
        });
        shot("list-editor",1480,860,1);
        ui(()->app.current().dock.undo.fire());until(()->!app.current().loading);
        ui(()->{var s=app.current();assertEquals("[10, 20, 30]",s.player.trace().result());
            assertEquals(s.player.trace().size()-1,s.player.index());assertTrue(s.dock.undo.isDisabled());
            s.dock.clear();});
        until(()->!app.current().loading);
        ui(()->assertEquals("[]",app.current().player.trace().result()));
    }
    @Test @Order(9) void presentationAndThreeThemes()throws Exception{
        open("daily");
        ui(()->{app.current().seek(12);app.setTheme("白色");app.present(true);assertTrue(app.presenting);
            assertFalse(app.sidebar.isVisible()&&app.sidebar.getScene()!=null);});
        shot("presentation",1600,900,1);
        ui(()->{app.current().toggleCode();app.setTheme("米色");});
        shot("presentation-canvas",1366,768,1);
        ui(()->{app.current().toggleCode();app.present(false);app.setTheme("黑色");assertFalse(app.presenting);
            assertFalse(app.light);assertFalse(app.beige);assertEquals(12,app.current().player.index());});
        open("binary");
        ui(()->{app.current().reset();});
        until(()->!app.current().loading);
        for(String theme:List.of("黑色","白色","米色")){
            ui(()->{app.setTheme(theme);layout(910,512);
                var root=app.window.getScene().getRoot();assertTrue(root.getStyleClass().contains("light")==!theme.equals("黑色"));
                assertTrue(root.getStyleClass().contains("beige")==theme.equals("米色"));
                var s=app.current();assertTrue(s.watch.language.isVisible());assertTrue(s.watch.language.getWidth()>=55);
                s.seek(2);
                assertEquals(s.player.frame().line(),s.watch.editor.highlightedLine());});
        }
        ui(()->app.setTheme("黑色"));
    }
    @Test @Order(10) void comparePairsAndStops()throws Exception{
        ui(()->{app.switchTo(AlgoStudio.ScreenMode.COMPARE);app.comparison.showSources(true);});
        for(Language language:languages){
            ui(()->app.switchLanguage(language));
            for(int i=0;i<Comparison.PAIRS.size();i++){
                int choice=i;Comparison.Pair pair=Comparison.PAIRS.get(i);
                ui(()->app.comparison.choose(choice));
                until(()->app.comparison.ready());
                ui(()->{
                    var cmp=app.comparison;
                    var a=cmp.result(true);var b=cmp.result(false);
                    assertEquals(language,cmp.source(true).language());
                    assertEquals(language,cmp.source(false).language());
                    assertTrue(cmp.source(true).getCode().equals(app.course(pair.a()).solution()));
                    assertTrue(cmp.source(false).getCode().equals(app.course(pair.b()).solution()));
                    int total=Math.max(a.size(),b.size());
                    cmp.seek(total/2);
                    assertEquals(a.at(Math.min(a.size()-1,total/2)).line(),cmp.source(true).highlightedLine());
                    assertEquals(b.at(Math.min(b.size()-1,total/2)).line(),cmp.source(false).highlightedLine());
                    cmp.seek(Integer.MAX_VALUE);assertEquals(total-1,cmp.index());
                    if(!Set.of(4,8).contains(choice))assertEquals(a.result(),b.result(),pair.title());
                    assertEquals(a.size(),a.last().stats().events());assertEquals(b.size(),b.last().stats().events());
                    cmp.seek(0);int line=a.at(1).line();
                    cmp.source(true).setBreakpoints(Set.of(line));cmp.nextBreakpoint();
                    assertEquals(1,cmp.index());
                    assertTrue(cmp.controls.markerSegments()>0,"必须在对比时间轴画出断点");
                    cmp.source(true).setBreakpoints(Set.of());
                    assertEquals(0,cmp.controls.markerSegments());
                    cmp.seek(Math.min(total-1,8));
                });
                if(choice==0&&language==Language.JAVA)shot("compare-code",1600,960,1);
                if(choice==4&&language==Language.CPP)shot("cpp-graphs",1620,980,1);
                if(choice==3&&language==Language.PYTHON)shot("python-compare",1620,980,1);
            }
        }
        ui(()->{app.comparison.showSources(false);app.switchLanguage(false);app.switchTo(AlgoStudio.ScreenMode.LEARN);});
        until(()->app.current().ready());
    }
    private void command(int choice,String value,String output,boolean more)throws Exception{
        ui(()->{
            var s=app.current();
            s.speed(.25);
            s.dock.action.getSelectionModel().select(choice);
            s.dock.data.setText(value);
            s.dock.run.fire();
        });
        until(()->!app.current().loading);
        ui(()->{
            var s=app.current();s.pause();
            assertEquals(output,s.player.trace().result(),s.input);
            if(more)assertEquals(Op.COMMAND,s.player.frame().op(),s.input);
            assertEquals(s.player.frame().line(),s.watch.editor.highlightedLine(),s.input);
        });
    }
    @Test @Order(11) void hashHeapAndLanguagePosition()throws Exception{
        for(Language language:languages){
            ui(()->{app.switchLanguage(language);app.setTheme(switch(language){case JAVA->"黑色";case CPP->"米色";case PYTHON->"白色";});});
            open("hash-editor");
            command(0,"1 10 6 60 11 110","[[1, 10], [6, 60], [11, 110]]",false);
            command(1,"6 61","[[1, 10], [6, 61], [11, 110]]",true);
            command(2,"11","[[1, 10], [6, 61], [11, 110]]",true);
            command(3,"6","[[1, 10], [11, 110]]",true);
            int step=fx(()->{
                var s=app.current();int k=s.player.index();var t=s.player.trace();
                while(k<t.size()-1&&t.at(k).op()!=Op.UPDATE_EDGE)k++;
                assertEquals(Op.UPDATE_EDGE,t.at(k).op());s.seek(k);return k;
            });
            if(language==Language.CPP)shot("cpp-hash-editor",1536,920,1);
            if(nativeEnabled){
                String script=fx(()->app.current().input);
                for(Language target:List.of(languages.get((language.ordinal()+1)%languages.size()),language)){
                    ui(()->app.current().watch.language.getItems().get(target.ordinal()).fire());
                    until(()->app.current().ready()&&!app.current().loading);
                    ui(()->{
                        var s=app.current();assertEquals(target,s.language);
                        assertEquals(step,s.player.index());assertEquals(script,s.input);
                        assertEquals(Op.UPDATE_EDGE,s.player.frame().op());
                        assertEquals(s.player.frame().line(),s.watch.editor.highlightedLine());
                    });
                }
            }
            ui(()->app.current().dock.undo.fire());
            until(()->!app.current().loading);
            assertEquals("[[1, 10], [6, 61], [11, 110]]",fx(()->app.current().player.trace().result()));
            open("heap-ops");
            command(1,"1 8 5 2","[]",false);
            command(2,"9","[]",true);
            command(3,"","[9]",true);
            command(4,"","[9, 9]",true);
            ui(()->{
                var s=app.current();var t=s.player.trace();int k=s.player.index();
                while(k<t.size()-1&&t.at(k).op()!=Op.SWAP)k++;
                assertEquals(Op.SWAP,t.at(k).op());s.seek(k);
            });
            if(language==Language.JAVA)shot("heap-editor",1520,920,1);
            command(5,"","[9, 9, 8, 5, 2, 1]",true);
            ui(()->app.current().runInput("7 9 2\nmin"));
            until(()->!app.current().loading);
            command(2,"17","[2, 7, 9]",true);
            command(3,"","[2, 7, 9, 17]",true);
            assertEquals("7 9 2\nmin\ndrain\npush 17\ntop",fx(()->app.current().input));
            ui(()->app.current().dock.clear());
            until(()->!app.current().loading);
            String original=fx(()->app.current().input);
            ui(()->{var s=app.current();s.dock.action.getSelectionModel().select(4);s.dock.run.fire();});
            until(()->!app.current().loading);
            assertEquals(original,fx(()->app.current().input));
        }
        ui(()->{app.switchLanguage(false);app.setTheme("黑色");});
        open("binary");
    }
    @Test @Order(12) void comparePreservesTimelineAndLanguageBreaks()throws Exception{
        Assumptions.assumeTrue(System.getProperty("algostudio.cpp.runner")!=null);
        ui(()->{
            app.switchLanguage(false);app.switchTo(AlgoStudio.ScreenMode.COMPARE);
            app.comparison.choose(0);app.comparison.showSources(true);
        });
        until(()->app.comparison.ready());
        int line=fx(()->{
            var c=app.comparison;layout(1500,900);c.seek(12);
            int n=c.result(false).at(c.result(false).size()-3).line();
            c.source(false).setBreakpoints(Set.of(n));
            assertTrue(c.controls.markerSegments()>0);
            return n;
        });
        for(Language language:List.of(Language.PYTHON,Language.CPP,Language.JAVA)){
            ui(()->{
                var c=app.comparison;
                var pos=cn.algostudio.library.CppCatalog.sourcePosition("quick",c.result(false),12);
                app.switchLanguage(language);
                assertEquals(pos.line(language),c.source(false).highlightedLine());
            });
            until(()->app.comparison.ready());
            ui(()->{
                var c=app.comparison;
                assertEquals(language,c.source(true).language());
                assertEquals(12,c.index());
                assertEquals(c.result(false).at(12).line(),c.source(false).highlightedLine());
                assertEquals(language==Language.JAVA?Set.of(line):Set.of(),c.source(false).breakpoints());
                assertEquals(language==Language.JAVA,c.controls.markerSegments()>0);
            });
        }
        ui(()->{
            app.comparison.source(false).setBreakpoints(Set.of());
            app.switchTo(AlgoStudio.ScreenMode.LEARN);
        });
        until(()->app.current().ready());
    }
    @Test @Order(13) void taskSearchAndPresentation()throws Exception{
        ui(()->{
            layout(1366,768);
            var fonts=javafx.scene.text.Font.getFamilies();
            if(!fonts.contains("Microsoft YaHei UI")&&fonts.contains("Noto Sans CJK SC")){
                assertEquals("Noto Sans CJK SC",app.sidebar.search.getFont().getFamily());
                var input=(TextField)app.current().lookup("#quick-input");
                String family=fonts.contains("Noto Sans Mono CJK SC")?"Noto Sans Mono CJK SC":"Noto Sans CJK SC";
                assertEquals(family,input.getFont().getFamily());
            }
            // Three scenarios and the alternative method at rank 842 contain 有序日志.
            // A method name must find its parent question exactly once.
            var expected=new HashSet<Object>();
            for(int rank:List.of(34,43,60,842)){
                app.sidebar.search.setText("ct"+rank);
                assertEquals(1,app.sidebar.tree.getItems().size(),"ct"+rank);
                assertTrue(expected.addAll(app.sidebar.tree.getItems()));
            }
            app.sidebar.search.setText("有序日志");
            assertEquals(expected.size(),app.sidebar.tree.getItems().size());
            assertEquals(expected,new HashSet<>(app.sidebar.tree.getItems()));
            app.sidebar.search.setText("有序日志里");
            assertEquals(1,app.sidebar.tree.getItems().size());
            app.sidebar.search.getOnAction().handle(new javafx.event.ActionEvent());
            app.sidebar.search.clear();
        });
        until(()->app.current().ready());
        ui(()->{
            assertEquals("binary",app.current().lesson.id());
            var s=app.current();
            s.mode("默写模式");layout(1366,768);
            assertNotNull(s.lookup("#leetcode-practice"));
            assertTrue(s.lookupAll(".label").stream().filter(Label.class::isInstance).map(Label.class::cast)
                    .anyMatch(x->s.lesson.scenario().equals(x.getText())));
            s.returnDemo();
        });
    }
    @Test @Order(14) void answeringDoesNotAdvanceUntilConfirmed()throws Exception{
        open("jump2");
        ui(()->{
            var s=app.current();s.mode("预测模式");layout(1366,768);
            for(int i=0;i<12&&s.player.question()==null;i++)s.step();
            var q=s.player.question();assertNotNull(q);assertTrue(q.accepts("是"));
            int before=s.player.index();long wrong=app.store.number("miss","jump2",0);
            Button choice=(Button)s.lookup("#quiz-choice-1");assertNotNull(choice);
            choice.fire();choice.fire();
            assertEquals(before,s.player.index());assertNull(s.player.question());
            assertEquals(1+wrong,app.store.number("miss","jump2",0));
            assertFalse(app.store.get("review","jump2").isBlank());
            ((Button)s.lookup("#quiz-reveal")).fire();
            assertEquals(before+1,s.player.index());
            assertEquals(s.player.frame().line(),s.watch.editor.highlightedLine());
            s.returnDemo();
        });
        open("binary");
        ui(()->app.current().runInput("1 3 5 9\n5"));
        until(()->!app.current().loading);
        ui(()->{
            var s=app.current();s.mode("预测模式");layout(1400,830);
            while(s.player.question()==null&&s.player.index()<s.player.trace().size()-1)s.step();
            assertEquals("2",s.player.question().answer());
            TextField box=(TextField)s.lookup("#quiz-answer");
            box.setText("2");s.step();
            assertEquals("2",box.getText());
            long right=app.store.number("quiz","binary",0);
            box.getOnAction().handle(new javafx.event.ActionEvent());
            assertEquals(1+right,app.store.number("quiz","binary",0));
            s.step();assertEquals("2",s.player.frame().vars().get("mid"));
            s.returnDemo();
        });
    }
    private void switchToSource(boolean cpp) throws Exception {
        switchToSource(Language.of(cpp));
    }
    private void switchToSource(Language language) throws Exception {
        ui(()->app.current().watch.language.getItems().get(language.ordinal()).fire());
        until(()->app.current().language==language&&app.current().ready()&&!app.current().loading);
        // A headless stage does not run the normal window layout pass. Apply its skins
        // before querying the descendants of the split pane or checking the gutter.
        ui(()->layout(1366,768));
    }
    @Test @Order(15) void languageSwitchCarriesCanvasAndInspectorAcrossASecondSwitch() throws Exception {
        Assumptions.assumeTrue(System.getProperty("algostudio.cpp.runner")!=null);
        open("coin-change");switchToSource(false);
        ui(()->app.current().runInput("2\n3"));
        until(()->app.current().ready()&&!app.current().loading);
        var board=fx(()->{
            var s=app.current();s.returnDemo();layout(1440,900);
            int step=0;
            while(s.player.trace().at(step).op()!=Op.PRUNE)step++;
            s.seek(step);s.canvas.zoom(1.55);s.watch.inspector.getSelectionModel().select(2);
            return s.canvas;
        });
        var at=fx(()->app.current().player.index());
        var frame=fx(()->app.current().player.frame());
        var zoom=fx(board::getZoom);
        switchToSource(true);
        ui(()->{
            var s=app.current();layout(1440,900);
            assertSame(board,s.canvas);assertEquals(zoom,s.canvas.getZoom(),.001);
            assertEquals(2,s.watch.inspector.getSelectionModel().getSelectedIndex());
            assertEquals(at,s.player.index());assertEquals(frame.board(),s.player.frame().board());
            assertEquals("continue;",s.watch.editor.getCode().lines().toList().get(s.watch.editor.highlightedLine()-1).split("//")[0].strip());
            assertFalse(s.player.playing());
            var position=cn.algostudio.library.CppCatalog.sourcePosition(s.lesson.id(),s.player.trace(),at);
            assertTrue(app.switchLanguage(Language.PYTHON));
            assertEquals(position.pythonLine(),app.current().watch.editor.highlightedLine());
            assertEquals((at+1)+" / "+s.player.trace().size(),app.current().transport.counter.getText());
            assertTrue(app.switchLanguage(false));
            assertEquals(frame.line(),app.current().watch.editor.highlightedLine(),"Preview Java line without waiting for the worker");
            assertTrue(app.switchLanguage(true));
            assertEquals(s.player.frame().line(),app.current().watch.editor.highlightedLine(),"Second switch must keep the C++ line");
        });
        until(()->app.current().ready()&&!app.current().loading);
        ui(()->{
            var s=app.current();assertSame(board,s.canvas);assertEquals(at,s.player.index());
            assertEquals(zoom,s.canvas.getZoom(),.001);
            assertEquals(frame.op(),s.player.frame().op());assertEquals(s.player.frame().line(),s.watch.editor.highlightedLine());
            s.seek(at-1);s.step();assertEquals(at,s.player.index());
            s.runInput("1 2 5\n11");
        });
        until(()->!app.current().loading);
        ui(()->{var s=app.current();assertEquals(1.,s.canvas.getZoom(),.001);assertEquals(0,s.player.index());assertEquals("3",s.player.trace().result());});
        switchToSource(false);
    }
    @Test @Order(16) void languageSwitchKeepsUnsubmittedAndGradedPredictionWithoutDoubleCounting() throws Exception{
        Assumptions.assumeTrue(System.getProperty("algostudio.cpp.runner")!=null);
        open("binary");switchToSource(false);
        ui(()->app.current().runInput("1 3 5 9\n5"));
        until(()->app.current().ready()&&!app.current().loading);
        int at=fx(()->{
            var s=app.current();s.mode("预测模式");layout(1366,768);
            for(int i=0;i<6&&s.player.question()==null;i++)s.step();
            assertEquals("2",s.player.question().answer());
            ((TextField)s.lookup("#quiz-answer")).setText("2");
            return s.player.index();
        });
        long right=fx(()->app.store.number("quiz","binary",0));
        switchToSource(Language.PYTHON);
        ui(()->{
            var s=app.current();assertEquals(at,s.player.index());assertTrue(s.player.predicting());
            assertEquals("2",((TextField)s.lookup("#quiz-answer")).getText());
        });
        switchToSource(true);
        ui(()->{
            var s=app.current();assertEquals(at,s.player.index());assertTrue(s.player.predicting());
            assertNotNull(s.player.question(),"A language switch must keep the same prediction");
            TextField field=(TextField)s.lookup("#quiz-answer");assertNotNull(field);assertEquals("2",field.getText());
            field.getOnAction().handle(new javafx.event.ActionEvent());
            assertEquals(right+1,app.store.number("quiz","binary",0));assertNull(s.player.question());
        });
        switchToSource(Language.PYTHON);
        ui(()->{
            var s=app.current();assertEquals(at,s.player.index());assertNull(s.player.question());
            assertNotNull(s.lookup("#quiz-reveal"));
            assertEquals(right+1,app.store.number("quiz","binary",0));
        });
        switchToSource(false);
        ui(()->{
            var s=app.current();assertEquals(at,s.player.index());assertNull(s.player.question());
            assertEquals(right+1,app.store.number("quiz","binary",0));
            ((Button)s.lookup("#quiz-reveal")).fire();
            assertEquals(at+1,s.player.index());assertEquals("2",s.player.frame().vars().get("mid"));
            assertEquals(right+1,app.store.number("quiz","binary",0));s.returnDemo();
        });
    }
    @Test @Order(17) void playbackOnlyResumesIfDestinationIsNotABreakpoint() throws Exception {
        Assumptions.assumeTrue(System.getProperty("algostudio.cpp.runner")!=null);
        open("non-overlap");switchToSource(false);
        ui(()->{
            var s=app.current();s.returnDemo();s.seek(2);s.speed(.25);s.watch.editor.setBreakpoints(Set.of(s.player.frame().line()));s.toggle();
        });
        switchToSource(true);
        ui(()->{var s=app.current();assertTrue(s.player.playing());assertEquals(2,s.player.index());assertEquals(.25,s.player.speed());});
        switchToSource(Language.PYTHON);
        ui(()->{
            var s=app.current();assertTrue(s.player.playing());assertEquals(2,s.player.index());assertEquals(.25,s.player.speed());
            assertEquals(s.player.frame().line(),s.watch.editor.highlightedLine());
        });
        switchToSource(false);
        ui(()->{
            var s=app.current();assertEquals(2,s.player.index());
            assertTrue(s.watch.editor.breakpoints().contains(s.player.frame().line()),"Java-only breakpoint was not restored");
            assertFalse(s.player.playing());
            assertEquals(s.player.frame().line(),s.watch.editor.highlightedLine());
            s.watch.editor.setBreakpoints(Set.of());s.speed(1.);
        });
    }
    @Test @Order(18) void firstLayoutAfterSwitchShowsTheActiveLinkedListStatement() throws Exception {
        Assumptions.assumeTrue(System.getProperty("algostudio.cpp.runner")!=null);
        open("list-editor");switchToSource(false);
        ui(()->app.current().runInput(Catalog.get("list-editor").examples().getFirst().input()));
        until(()->app.current().ready()&&!app.current().loading);
        var step=fx(()->{
            var s=app.current();s.returnDemo();layout(1076,529);
            int bottom=0;
            for(int i=1;i<s.player.trace().size();i++){
                if(s.player.trace().at(i).line()>s.player.trace().at(bottom).line())bottom=i;
            }
            s.seek(bottom);
            assertTrue(s.player.frame().line()>30,"The test needs a statement below the initial viewport");
            return bottom;
        });
        for(Language language:List.of(Language.CPP,Language.PYTHON,Language.JAVA)){
            int expected=fx(()->{
                var s=app.current();
                var pos=cn.algostudio.library.CppCatalog.sourcePosition(s.lesson.id(),s.player.trace(),step);
                int line=pos.line(language);
                s.watch.language.getItems().get(language.ordinal()).fire();
                // Stay on the same FX turn. A deferred scroll would flash the file header.
                layout(1076,529);
                var editor=app.current().watch.editor;
                assertEquals(line,editor.highlightedLine());
                var code=(org.fxmisc.richtext.CodeArea)editor.lookup(".code-area");
                assertTrue(code.allParToVisibleParIndex(line-1).isPresent(),"First layout must include line "+line);
                var gutter=code.getParagraphGraphic(line-1);
                assertNotNull(gutter);
                assertTrue(gutter.getStyleClass().contains("j-gutter-active"));
                var row=gutter.getParent();
                var bounds=code.sceneToLocal(row.localToScene(row.getLayoutBounds()));
                assertTrue(Math.min(bounds.getMaxY(),code.getHeight())-Math.max(bounds.getMinY(),0)>=8);
                return line;
            });
            until(()->app.current().language==language&&app.current().ready()&&!app.current().loading);
            ui(()->{
                var s=app.current();assertEquals(step.intValue(),s.player.index());
                assertEquals(expected,s.player.frame().line());
                assertEquals(expected,s.watch.editor.highlightedLine());
            });
        }
    }
    @SuppressWarnings("unchecked")
    private void filter(String selector,String value) {
        ComboBox<String> box=(ComboBox<String>)app.sidebar.lookup(selector);
        assertTrue(box.getItems().contains(value));
        box.setValue(value);
        layout(1540,940);
    }

    @Test @Order(19) void codeTopRanksFrequenciesAndDifficulty()throws Exception{
        ui(()->{
            app.setTheme("黑色");layout(1540,940);
            var sidebar=app.sidebar;
            sidebar.search.clear();
            filter("#course-mode","CodeTop 100");
            assertEquals(100,sidebar.tree.getItems().size());
            sidebar.tree.scrollTo(0);layout(1540,940);
            assertTrue(sidebar.tree.lookupAll(".ct-badge").stream().map(Label.class::cast)
                    .anyMatch(l->l.getText().equals("CT 1 · 1235 次")));
            assertTrue(sidebar.getWidth()>=235,"Rank and algorithm name need room after resize");
            List<?> rankedRows=List.copyOf(sidebar.tree.getItems());
            Map<Integer,List<Object>> frequencies=new TreeMap<>();
            for(var item:cn.algostudio.library.CodeTop.top100()){
                Object target=rankedRows.get(item.rank()-1);
                frequencies.computeIfAbsent(item.frequency(),k->new ArrayList<>()).add(target);
                for(String name:List.of(item.sourceTitle(),item.title())){
                    sidebar.search.setText(name);
                    assertEquals(target,((List<?>)sidebar.tree.getItems()).getFirst(),name);
                }
                sidebar.search.setText(item.badge());
                assertEquals(List.of(target),sidebar.tree.getItems(),item.badge());
            }
            for(var group:frequencies.entrySet()){
                sidebar.search.setText(group.getKey()+" 次");
                assertEquals(group.getValue(),sidebar.tree.getItems(),"Same frequency keeps rank order");
            }
            sidebar.search.setText("二分查找");
            assertTrue(sidebar.tree.getItems().size()>1);
            filter("#course-mode","按最优解分类");
            assertEquals(rankedRows.get(42),((List<?>)sidebar.tree.getItems()).get(1));
            sidebar.search.setText("路径总和");
            assertEquals(rankedRows.get(92),((List<?>)sidebar.tree.getItems()).get(1));
            filter("#course-mode","CodeTop 100");
            sidebar.search.setText("LRU 缓存机制");assertEquals(1,sidebar.tree.getItems().size());
            sidebar.search.setText("最长上升子序列");assertEquals(1,sidebar.tree.getItems().size());
            sidebar.search.setText("276次");assertEquals(1,sidebar.tree.getItems().size());
            sidebar.search.setText("68 次");assertEquals(3,sidebar.tree.getItems().size());
            sidebar.search.setText("9999次");assertTrue(sidebar.tree.getItems().isEmpty());
            sidebar.search.clear();
            ((Button)sidebar.lookup("#course-filters")).fire();
            for(int[] limits:List.of(new int[]{300,80,180,40},new int[]{500,126,295,79})){
                ((Button)sidebar.lookup("#browse-ct"+limits[0])).fire();
                var target=List.copyOf((List<?>)sidebar.tree.getItems());
                assertEquals(limits[0],target.size());
                assertEquals(rankedRows,target.subList(0,100));
                sidebar.search.setText("ct"+limits[0]);
                assertEquals(List.of(target.getLast()),sidebar.tree.getItems());
                sidebar.search.setText("ct"+(limits[0]+1));assertTrue(sidebar.tree.getItems().isEmpty());
                sidebar.search.clear();
                int k=1;
                for(String level:List.of("简单","中等","困难")){
                    filter("#course-difficulty",level);
                    assertEquals(limits[k++],sidebar.tree.getItems().size());
                }
                filter("#course-difficulty","全部难度");
                assertEquals(target,sidebar.tree.getItems());
            }
            sidebar.search.setText("反转链表");
            assertTrue(sidebar.tree.getItems().size()>=2);
            assertEquals(rankedRows.get(2),((List<?>)sidebar.tree.getItems()).getFirst());
            Object other=((List<?>)sidebar.tree.getItems()).get(1);
            for(String query:List.of("Offer 24","LCR 141","ct298")){
                sidebar.search.setText(query);
                assertEquals(List.of(other),sidebar.tree.getItems());
            }
            for(String query:List.of("Offer 59-II","LCR 184","面试题 08.05","#404","ct500")){
                sidebar.search.setText(query);assertEquals(1,sidebar.tree.getItems().size(),query);
            }
            sidebar.search.clear();
            ((Button)sidebar.lookup("#browse-ct100")).fire();
            assertEquals(rankedRows,sidebar.tree.getItems());
            var modes=(ComboBox<?>)sidebar.lookup("#course-mode");
            assertTrue(modes.getItems().stream().noneMatch(v->v.toString().contains("新增")));
            var grouped=(CheckBox)sidebar.lookup("#group-ranked");
            for(String level:List.of("简单","中等","困难","全部难度")){
                filter("#course-difficulty",level);
                var flat=List.copyOf((List<?>)sidebar.tree.getItems());
                assertEquals(switch(level){case "简单"->29;case "中等"->61;case "困难"->10;default->100;},flat.size());
                grouped.fire();sidebar.search.setText("ct");
                assertTrue(sidebar.tree.getItems().containsAll(flat));
                sidebar.search.setText("ct101");assertTrue(sidebar.tree.getItems().isEmpty());
                sidebar.search.clear();grouped.fire();assertEquals(flat,sidebar.tree.getItems());
            }
            ((Button)sidebar.lookup("#course-filters")).fire();
            sidebar.search.setText("LCR 140");assertEquals(1,sidebar.tree.getItems().size());
            sidebar.search.setText("ct20");assertEquals(1,sidebar.tree.getItems().size());
            sidebar.search.getOnAction().handle(new javafx.event.ActionEvent());
            sidebar.search.clear();sidebar.tree.scrollTo(0);
        });
        until(()->app.current().ready()&&!app.current().loading);
        switchToSource(nativeEnabled?Language.CPP:Language.JAVA);
        ui(()->{
            StudyView s=app.current();assertEquals("reverse-between",s.lesson.id());
            layout(1540,940);s.seek(5);
            assertTrue(((Label)s.lookup("#codetop-rank")).getText().contains("276 次"));
            assertTrue(((Button)s.lookup("#leetcode")).getAccessibleText().contains("92"));
            assertTrue(((MenuButton)s.lookup("#method-select")).getText().contains("最优解"));
            assertEquals(s.player.frame().line(),s.watch.editor.highlightedLine());
        });
        shot("codetop-new",1540,940,1);
        ui(()->{
            var s=app.current();
            s.pages.getSelectionModel().select(StudyView.GUIDE);layout(1366,768);
            assertTrue(((Label)s.lookup("#method-name")).getText().contains("区间头插"));
            assertTrue(((Label)s.lookup("#codetop-guide")).getText().contains("第 20 名"));
            assertTrue(((Label)s.lookup("#method-reason")).getText().contains("连接"));
            s.pages.getSelectionModel().selectFirst();
            filter("#course-mode","按最优解分类");
            app.sidebar.search.setText("ct20");assertEquals(2,app.sidebar.tree.getItems().size());
            app.sidebar.search.setText("最优解");
            int groups=(int)cn.algostudio.library.CodeTop.all().stream().map(cn.algostudio.library.CodeTop.Entry::category).distinct().count();
            assertEquals(CodeTop.LIMIT+groups,app.sidebar.tree.getItems().size());
            app.sidebar.search.setText("Morris");assertTrue(app.sidebar.tree.getItems().size()>=5);
            app.sidebar.search.clear();
        });
    }
    @Test @Order(20) void codeTopMethodSwitchKeepsInputAndLanguage()throws Exception{
        ui(()->{
            layout(1540,940);app.setTheme("米色");
            filter("#course-mode","CodeTop 100");
            app.sidebar.tree.scrollTo(0);
            app.openWithInput("unique","abbaefgh");
        });
        until(()->app.current().ready()&&!app.current().loading);
        Language methodLanguage=nativeEnabled?Language.CPP:Language.JAVA;
        switchToSource(methodLanguage);
        ui(()->{
            var s=app.current();layout(1540,940);s.seek(3);
            var menu=(MenuButton)s.lookup("#method-select");
            assertEquals(3,menu.getItems().size());
            menu.getItems().stream().filter(m->"solve-unique-set".equals(m.getId())).findFirst().orElseThrow().fire();
        });
        until(()->app.current().ready()&&!app.current().loading);
        ui(()->{
            var s=app.current();layout(1540,940);assertEquals("unique-set",s.lesson.id());
            assertEquals(methodLanguage,s.language);assertEquals("abbaefgh",s.input);assertEquals("6",s.player.trace().result());
            assertTrue(((Label)s.lookup("#codetop-rank")).getText().contains("1235 次"));
            assertEquals(1,((MenuButton)s.lookup("#method-select")).getItems().stream()
                .filter(item->item.getText().startsWith("最优解")).count());
            assertEquals(0,s.player.index());assertEquals(s.player.frame().line(),s.watch.editor.highlightedLine());
            s.seek(10);s.pages.getSelectionModel().select(StudyView.GUIDE);layout(1536,960);
            assertTrue(((Label)s.lookup("#method-name")).getText().contains("集合收缩窗口"));
        });
        shot("codetop-methods",1536,960,1);
        ui(()->((Button)app.current().lookup("#guide-unique")).fire());
        until(()->app.current().ready()&&!app.current().loading);
        ui(()->{
            assertEquals("unique",app.current().lesson.id());assertEquals("abbaefgh",app.current().input);
            assertEquals(methodLanguage,app.current().language);layout(1540,940);
            assertEquals(0,app.current().player.index());
            filter("#course-mode","算法分类");
            app.sidebar.search.setText("ct");assertEquals(CodeTop.LIMIT,app.sidebar.tree.getItems().size());
            app.sidebar.search.clear();
        });
        switchToSource(false);
    }
    @Test @Order(21) void codeTopTreeThreadsAndAutomatonScreens()throws Exception{
        ui(()->{app.setTheme("白色");filter("#course-mode","CodeTop 100");});
        open("sum-root-numbers");
        ui(()->{
            var s=app.current();
            for(int i=0;i<s.player.trace().size();i++){
                if(s.player.trace().at(i).board().networks().stream().flatMap(n->n.edges().stream())
                        .anyMatch(e->e.label().equals("回"))){s.seek(i);return;}
            }
            fail("Tree traversal never displays a temporary link");
        });
        shot("codetop-morris",1500,930,1);
        ui(()->app.setTheme("黑色"));
        open("repeated-subarray");
        ui(()->{
            app.sidebar.tree.scrollTo(24);
            var s=app.current();s.seek(s.player.trace().size()*3/4);
        });
        shot("codetop-automaton",1660,970,1);
        ui(()->filter("#course-mode","算法分类"));
    }
    @Test @Order(22) void codeTopMultiMethodMenuRoundTrip()throws Exception{
        ui(()->{
            app.setTheme("白色");
            layout(1490,930);
            filter("#course-mode","按最优解分类");
            app.sidebar.search.setText("ct68");
            app.openWithInput("rand10","7 5 4 2");
        });
        until(()->app.current().ready()&&!app.current().loading);
        switchToSource(false);
        for(String option:List.of("rand10-basic","rand10-bits","rand10")){
            ui(()->{
                layout(1490,930);
                var s=app.current();
                s.seek(s.player.trace().size()-1);
                var menu=(MenuButton)s.lookup("#method-select");
                assertEquals(3,menu.getItems().size());
                menu.getItems().stream().filter(m->m.getId().equals("solve-"+option)).findFirst().orElseThrow().fire();
            });
            until(()->option.equals(app.current().lesson.id())&&app.current().ready()&&!app.current().loading);
            ui(()->{
                var s=app.current();
                layout(1490,930);
                assertFalse(s.cpp);
                assertEquals("7 5 4 2",s.input);
                assertEquals(0,s.player.index());
                assertEquals(s.player.frame().line(),s.watch.editor.highlightedLine());
                assertEquals(switch(option){case "rand10"->"6";case "rand10-basic"->"3";default->"4";},s.player.trace().result());
                assertTrue(((Label)s.lookup("#codetop-rank")).getText().contains("97 次"));
            });
        }
        ui(()->{
            app.sidebar.search.clear();
            app.sidebar.search.setText("最优解");
            app.sidebar.tree.scrollTo(0);
            app.openWithInput("unique","abbaefgh");
        });
        until(()->app.current().ready()&&!app.current().loading);
        ui(()->app.current().seek(6));
        shot("codetop-categories",1580,960,1);
        ui(()->{
            var s=app.current();
            for(int w:List.of(1450,1190,1050,982,902,1366)){
                layout(w,740);
                var menu=(MenuButton)s.lookup("#method-select");
                assertTrue(menu.isVisible(), "Missing solver menu at "+w);
                assertTrue(menu.getWidth()>40&&menu.getWidth()<=245, "Clipped solver menu at "+w);
                assertTrue(s.lookup("#leetcode").isVisible());
            }
            app.sidebar.search.clear();
            filter("#course-mode","算法分类");
        });
    }
    @Test @Order(23) void codeTopSavedAlternativesShareRankAndFrequency()throws Exception{
        ui(()->{
            var bar=app.sidebar;
            var previous=app.store.flag("fav","unique-set");
            var best=app.store.flag("fav","unique");
            try{
                app.store.put("fav","unique-set",true);
                app.store.put("fav","unique",false);
                filter("#course-mode","我的收藏");
                for(var q:List.of("ct1","CodeTop 1","第 1 名","1235次","频度 1235","出现 1235 次",
                        "CT 1 · 1235 次","CodeTop 第 1 名 · 1235 次")){
                    bar.search.setText(q);
                    assertEquals(1,bar.tree.getItems().size(),q);
                }
                bar.search.setText("CT 1 · 123 次");assertTrue(bar.tree.getItems().isEmpty());
                bar.search.setText("最优解");assertTrue(bar.tree.getItems().isEmpty());
                bar.search.setText("ct");assertEquals(1,bar.tree.getItems().size());
                app.store.put("fav","unique",true);
                bar.search.setText("1235次");assertEquals(2,bar.tree.getItems().size());
                filter("#course-mode","CodeTop 100");assertEquals(1,bar.tree.getItems().size());
                filter("#course-mode","算法分类");assertEquals(1,bar.tree.getItems().size());
            }finally{
                app.store.put("fav","unique-set",previous);
                app.store.put("fav","unique",best);
                bar.search.clear();
                filter("#course-mode","算法分类");
            }
        });
    }
    @Test @Order(24) void languagePreferencesAndFileNames()throws Exception{
        try(var profile=new Store(testDir.resolve("language.db"))){
            assertEquals(Language.JAVA,AlgoStudio.preferredLanguage(profile));
            profile.put("prefs","cpp",true);
            assertEquals(Language.CPP,AlgoStudio.preferredLanguage(profile));
            profile.put("prefs","language","UNKNOWN");
            assertEquals(Language.CPP,AlgoStudio.preferredLanguage(profile));
            for(var language:Language.values()){
                profile.put("prefs","language",language.name());
                assertEquals(language,AlgoStudio.preferredLanguage(profile));
            }
        }
        assertEquals(Language.JAVA,AlgoStudio.sourceLanguage("测试.JAVA"));
        for(String name:List.of("solution.CXX","main.cpp","a.cc"))assertEquals(Language.CPP,AlgoStudio.sourceLanguage(name));
        assertEquals(Language.PYTHON,AlgoStudio.sourceLanguage("解答.Py"));
        assertThrows(IllegalArgumentException.class,()->AlgoStudio.sourceLanguage("not-a-script.py.txt"));
        assertEquals("求和.java",AlgoStudio.sourceName(Language.JAVA,"public class 求和 {}"));
        assertEquals("main.cpp",AlgoStudio.sourceName(Language.CPP,"int main() { return 0; }"));
        assertEquals("main.py",AlgoStudio.sourceName(Language.PYTHON,"print(42)"));
        assertEquals("Solution.py",AlgoStudio.sourceName(Language.PYTHON,"class Solution:\n    pass"));
    }
    @SuppressWarnings("unchecked")
    private ComboBox<String> languageMenu(){
        return (ComboBox<String>)stage.getScene().lookup("#language");
    }
    @Test @Order(25) void pythonSourcePrefixNotesAndPracticeAreExecutable()throws Exception{
        Assumptions.assumeTrue(nativeEnabled);
        open("binary");
        ui(()->{app.current().returnDemo();app.current().reset();});
        until(()->!app.current().loading);
        ui(()->{
            layout(1480,900);
            var s=app.current();s.seek(2);
            assertEquals(List.of("Java 21","C++20","Python 3.14"),languageMenu().getItems());
            languageMenu().setValue(Language.PYTHON.display());
            assertEquals(Language.PYTHON,app.language);
            assertEquals(Language.PYTHON,app.current().language);
        });
        until(()->app.current().ready()&&!app.current().loading);
        ui(()->{
            var s=app.current();layout(900,475);
            assertEquals("Python",s.watch.language.getText());
            assertTrue(s.watch.language.getWidth()>=75);
            assertTrue(s.watch.mode.getWidth()>=80);
            assertEquals(Language.PYTHON,s.watch.editor.language());
            assertEquals("PYTHON",app.store.get("prefs","language"));
            assertFalse(app.store.flag("prefs","cpp"));
            assertEquals(2,s.player.index());assertEquals("1",s.player.trace().result());
            assertEquals(s.player.frame().line(),s.watch.editor.highlightedLine());
            assertEquals(1,s.watch.language.getItems().stream().map(RadioMenuItem.class::cast).filter(RadioMenuItem::isSelected).count());
            assertTrue(((RadioMenuItem)s.watch.language.getItems().get(2)).isSelected());
            assertEquals("Solution.py",AlgoStudio.sourceName(s.language,s.lesson.solution()));
            assertEquals("main.py",AlgoStudio.sourceName(s.language,s.lesson.acm()));
            assertTrue(s.lesson.acm().startsWith(s.lesson.solution()+"\n"));
            assertTrue(s.watch.editor.breakpoints().isEmpty());
        });
        shot("python-binary",1440,900,1);
        long before=fx(()->app.store.number("solvedByLanguage","binary.py",0));
        ui(()->{
            var s=app.current();layout(1480,900);
            var menu=(MenuButton)s.watch.lookup("#source-options");
            var notes=(CheckMenuItem)menu.getItems().stream().filter(item->"inline-notes".equals(item.getId())).findFirst().orElseThrow();
            notes.setSelected(true);notes.fire();
            int line=s.player.frame().line();
            String code=s.watch.editor.getCode();
            assertTrue(code.contains("  # "));
            assertEquals(s.lesson.solution().lines().count(),code.lines().count());
            assertEquals(line,s.watch.editor.highlightedLine());
            s.watch.mode.getSelectionModel().select(1);
            String annotated=s.watch.editor.getCode();
            assertTrue(annotated.startsWith(code+"\n"));assertEquals(line,s.watch.editor.highlightedLine());
            int entry=(int)s.lesson.acm().lines().count();
            s.watch.editor.setBreakpoints(Set.of(line,entry));
            s.watch.mode.getSelectionModel().select(0);
            assertEquals(Set.of(line),s.watch.editor.breakpoints());
            s.watch.mode.getSelectionModel().select(1);
            assertEquals(Set.of(line,entry),s.watch.editor.breakpoints());
            s.watch.editor.setBreakpoints(Set.of());
            notes.setSelected(false);notes.fire();
            s.watch.mode.getSelectionModel().select(0);
            assertEquals(s.lesson.solution(),s.watch.editor.getCode());
            s.mode("默写模式");
            assertEquals(Language.PYTHON,s.practice.editor.language());
            assertTrue(s.practice.editor.getCode().contains("sys.stdin"));
            assertFalse(s.practice.editor.getCode().contains("class Solution"));
            s.practice.editor.setCode(annotated);s.practice.run();
        });
        until(()->!app.current().practice.running());
        ui(()->{
            var s=app.current();
            assertEquals(before+1,app.store.number("solvedByLanguage","binary.py",0));
            s.practice.editor.setCode("# 我自己的草稿\nprint(42)\n");
            app.switchLanguage(Language.CPP);
            assertNull(app.current().lookup("#source-language"),"切换默写语言时不应闪现参考实现");
        });
        until(()->app.current().writing());
        ui(()->{
            assertEquals(Language.CPP,app.current().practice.editor.language());
            assertNotEquals("# 我自己的草稿\nprint(42)\n",app.current().practice.editor.getCode());
            app.switchLanguage(Language.PYTHON);
        });
        until(()->app.current().writing());
        ui(()->{
            var s=app.current();
            assertEquals("# 我自己的草稿\nprint(42)\n",s.practice.editor.getCode());
            s.returnDemo();s.pages.getSelectionModel().select(StudyView.PERSONAL);layout(1366,768);
            assertTrue(s.lookupAll(".label").stream().filter(Label.class::isInstance).map(Label.class::cast)
                    .anyMatch(label->label.getText()!=null&&label.getText().contains("Python "+(before+1)+" 次")));
            s.pages.getSelectionModel().selectFirst();
        });
        everyBenchmarkEventMatchesEditorAndExplanation();
        open("combine");ui(()->{
            var s=app.current();s.seek(13);s.watch.inspector.getSelectionModel().select(1);app.setTheme("米色");
        });
        shot("python-combine",1600,960,1);
        switchToSource(Language.JAVA);
        ui(()->app.setTheme("黑色"));
    }
    @Test @Order(26) void pythonLabAndBreakpointsSurviveBackup()throws Exception{
        Assumptions.assumeTrue(nativeEnabled);
        open("binary");switchToSource(Language.PYTHON);
        String script="name = input()\nprint('你好', name)\n";
        int line=fx(()->{
            var s=app.current();s.seek(2);
            int n=s.player.frame().line();s.watch.editor.setBreakpoints(Set.of(n));
            app.switchTo(AlgoStudio.ScreenMode.LAB);
            var lab=app.lab;
            assertEquals(Language.PYTHON,lab.language());
            assertEquals(Language.PYTHON,lab.editor().language());
            String java=lab.source(Language.JAVA),cpp=lab.source(Language.CPP);
            lab.open(script);lab.setStdin("学习者\n");lab.editor().setBreakpoints(Set.of(2));
            for(Language target:List.of(Language.JAVA,Language.CPP,Language.PYTHON)){
                app.switchLanguage(target);
                assertEquals(target,lab.language());
                assertEquals(java,lab.source(Language.JAVA));assertEquals(cpp,lab.source(Language.CPP));
                assertEquals(script,lab.source(Language.PYTHON));
                assertEquals(Set.of(2),lab.breakpoint(Language.PYTHON));
            }
            assertEquals("学习者\n",lab.stdin());
            lab.run();return n;
        });
        until(()->!app.lab.isRunning());
        ui(()->{
            assertTrue(app.lab.output().contains("你好 学习者"),app.lab.output());
            assertTrue(app.lab.runCount()>0);
            app.saveAll();
        });
        var file=testDir.resolve("profile.json");app.store.backup(file);
        try(var restored=new Store(testDir.resolve("restored.db"))){
            restored.restore(file);
            assertEquals(Language.PYTHON,AlgoStudio.preferredLanguage(restored));
            assertEquals(script,restored.get("lab","source.py"));
            assertEquals("学习者\n",restored.get("lab","stdin.py"));
            assertEquals("2",restored.get("lab","breaks.py"));
            assertEquals(Integer.toString(line),restored.get("breaks","binary.py"));
            assertNotEquals(script,restored.get("lab","source"));
            assertNotEquals(script,restored.get("lab","source.cpp"));
        }
        ui(()->app.switchTo(AlgoStudio.ScreenMode.LEARN));
        until(()->app.current().ready()&&!app.current().loading);
        ui(()->{
            assertEquals(Set.of(line),app.current().watch.editor.breakpoints());
            app.current().watch.editor.setBreakpoints(Set.of());
        });
        switchToSource(Language.JAVA);
    }
    @Test @Order(27) void rapidSwitchRetainsSubmittedAndUnsubmittedInput()throws Exception{
        Assumptions.assumeTrue(nativeEnabled);
        open("binary");switchToSource(Language.JAVA);
        ui(()->{
            var s=app.current();s.returnDemo();
            s.runInput("1 2 4 8 16\n8");
            app.switchLanguage(Language.CPP);
            app.switchLanguage(Language.PYTHON);
        });
        until(()->!app.current().loading);
        ui(()->{
            var s=app.current();
            assertEquals(Language.PYTHON,s.language);
            assertEquals("1 2 4 8 16\n8",s.input);assertEquals("3",s.player.trace().result());
            s.watch.inspector.getSelectionModel().selectFirst();
            s.seek(2);s.dock.data.setText("2 4 6 8 10");s.dock.other.setText("6");
            var p=cn.algostudio.library.CppCatalog.sourcePosition("binary",s.player.trace(),2);
            for(var target:List.of(Language.CPP,Language.PYTHON,Language.JAVA)){
                app.switchLanguage(target);
                var preview=app.current();
                assertEquals(target,preview.language);assertEquals(p.line(target),preview.watch.editor.highlightedLine());
                assertEquals("L"+p.line(target),preview.position.getText());
                assertEquals("2 4 6 8 10\n6",preview.dock.proposed());
                assertEquals(s.canvas,preview.canvas);
                layout(1366,768);
                assertTrue(preview.watch.inspector.lookupAll(".label").stream().filter(Label.class::isInstance)
                        .map(Label.class::cast).anyMatch(label->"mid".equals(label.getText())),"预览时变量面板应保留当前帧");
            }
        });
        until(()->app.current().ready()&&!app.current().loading);
        ui(()->{
            var s=app.current();
            assertEquals("1 2 4 8 16\n8",s.input);
            assertEquals("2 4 6 8 10\n6",s.dock.proposed());
            assertEquals(2,s.player.index());
            s.dock.submit();app.switchLanguage(Language.PYTHON);
        });
        until(()->app.current().ready()&&!app.current().loading);
        ui(()->{
            var s=app.current();s.pause();
            assertEquals("2 4 6 8 10\n6",s.input);
            assertEquals("2",s.player.trace().result());
            assertEquals(s.player.frame().line(),s.watch.editor.highlightedLine());
        });
        switchToSource(Language.JAVA);
    }
    @Test @Order(28) void pythonCompareResumesAtTheSameStepAndRespectsBreakpoints()throws Exception{
        Assumptions.assumeTrue(nativeEnabled);
        open("binary");switchToSource(Language.JAVA);
        ui(()->{
            app.switchTo(AlgoStudio.ScreenMode.COMPARE);var c=app.comparison;
            c.choose(0);c.showSources(true);
        });
        until(()->app.comparison.ready());
        ui(()->{
            var c=app.comparison;c.speed(.25);c.seek(4);
            c.source(true).setBreakpoints(Set.of(c.result(true).at(4).line()));
            c.toggle();assertTrue(c.playing());
            app.switchLanguage(Language.CPP);app.switchLanguage(Language.PYTHON);
        });
        until(()->app.comparison.ready());
        ui(()->{
            var c=app.comparison;
            assertTrue(c.playing());assertEquals(4,c.index());
            for(boolean left:List.of(true,false)){
                assertEquals(Language.PYTHON,c.source(left).language());
                assertEquals(c.result(left).at(4).line(),c.source(left).highlightedLine());
            }
            app.switchLanguage(Language.JAVA);
        });
        until(()->app.comparison.ready());
        ui(()->{
            var c=app.comparison;
            assertFalse(c.playing());assertEquals(4,c.index());
            assertTrue(c.source(true).breakpoints().contains(c.source(true).highlightedLine()));
            c.source(true).setBreakpoints(Set.of());c.speed(1);
            app.switchTo(AlgoStudio.ScreenMode.LEARN);
            app.switchLanguage(Language.PYTHON);
            assertFalse(c.ready());
            app.switchTo(AlgoStudio.ScreenMode.COMPARE);
        });
        until(()->app.comparison.ready());
        ui(()->{
            var c=app.comparison;
            assertEquals(4,c.index());assertEquals(Language.PYTHON,c.source(true).language());
            c.showSources(false);app.switchTo(AlgoStudio.ScreenMode.LEARN);
        });
        switchToSource(Language.JAVA);
    }
    @Test @Order(29) void pythonCodeTopMethodsAndLinkedEditorCommands()throws Exception{
        Assumptions.assumeTrue(nativeEnabled);
        open("unique");switchToSource(Language.PYTHON);
        ui(()->app.openWithInput("unique","abbaefgh"));
        until(()->app.current().ready()&&!app.current().loading);
        for(var method:cn.algostudio.library.CodeTop.forProblem("unique").orElseThrow().methods()){
            ui(()->app.current().switchMethod(method.id()));
            until(()->app.current().ready()&&!app.current().loading);
            ui(()->{
                var s=app.current();layout(1430,900);
                assertEquals(Language.PYTHON,s.language);assertEquals(method.id(),s.lesson.id());
                assertEquals("abbaefgh",s.input);assertEquals("6",s.player.trace().result());
                assertTrue(((Label)s.lookup("#codetop-rank")).getText().contains("1235 次"));
                assertEquals(1,((MenuButton)s.lookup("#method-select")).getItems().stream()
                        .filter(item->item.getText().startsWith("最优解")).count());
                s.seek(3);assertEquals(s.player.frame().line(),s.watch.editor.highlightedLine());
            });
        }
        open("list-editor");
        command(0,"10 20 30","[10, 20, 30]",false);
        command(1,"5","[5, 10, 20, 30]",true);
        ui(()->{
            var s=app.current();
            s.dock.action.getSelectionModel().select(2);
            s.dock.data.setText("40");
        });
        switchToSource(Language.CPP);switchToSource(Language.PYTHON);
        ui(()->{
            var s=app.current();
            assertEquals(2,s.dock.action.getSelectionModel().getSelectedIndex());
            assertEquals("40",s.dock.data.getText());
            s.dock.run.fire();
        });
        until(()->!app.current().loading);
        ui(()->{
            var s=app.current();s.pause();
            assertEquals("[5, 10, 20, 30, 40]",s.player.trace().result());
            assertEquals("void",s.displayVariable("普通输入","void"));
            assertEquals("None",s.displayVariable("返回 · insert","void"));
            assertEquals("None",s.displayReturn("void"));
            s.seek(s.player.trace().size()-2);s.speed(1);
            assertEquals(s.player.frame().line(),s.watch.editor.highlightedLine());
        });
        shot("python-list-editor",1510,930,1);
        switchToSource(Language.JAVA);
    }
    @Test @Order(30) void pythonLessonOpensTheRealDebuggerAtTheHighlightedLine()throws Exception{
        Assumptions.assumeTrue(nativeEnabled);
        open("binary");switchToSource(Language.PYTHON);
        ui(()->{
            app.switchTo(AlgoStudio.ScreenMode.LAB);
            app.lab.setDraft(Language.PYTHON,"","",Set.of());
            app.switchTo(AlgoStudio.ScreenMode.LEARN);app.current().reset();
        });
        until(()->app.current().ready()&&!app.current().loading);
        int line=fx(()->{
            var s=app.current();s.seek(2);layout(1500,900);
            int active=s.watch.editor.highlightedLine();
            assertTrue(s.lesson.solution().lines().toList().get(active-1).contains("mid"));
            s.watch.editor.setBreakpoints(Set.of(active));
            ((Button)s.watch.lookup("#debug-source")).fire();
            assertEquals(Language.PYTHON,app.lab.language());
            assertEquals(s.lesson.acm(),app.lab.editor().getCode());
            assertEquals(s.input+"\n",app.lab.stdin());
            return active;
        });
        until(()->app.lab.isPaused()||!app.lab.isRunning());
        ui(()->{
            assertTrue(app.lab.isPaused(),app.lab.output());
            assertEquals(line,app.lab.editor().highlightedLine());
            app.lab.editor().setBreakpoints(Set.of());app.lab.stepOver();
        });
        until(()->app.lab.isPaused()&&app.lab.historySize()>=2||!app.lab.isRunning());
        ui(()->{
            assertTrue(app.lab.isPaused(),app.lab.output());
            int next=app.lab.editor().highlightedLine();assertNotEquals(line,next);
            app.lab.showPrevious();assertEquals(line,app.lab.editor().highlightedLine());
            app.lab.showLatest();assertEquals(next,app.lab.editor().highlightedLine());
        });
        shot("python-lesson-debug",1520,950,1);
        ui(()->app.lab.resume());
        until(()->!app.lab.isRunning());
        ui(()->{
            assertTrue(app.lab.output().contains("1"),app.lab.output());
            app.switchTo(AlgoStudio.ScreenMode.LEARN);
            var s=app.current();
            assertEquals(2,s.player.index());assertEquals(line,s.watch.editor.highlightedLine());
            assertEquals(Set.of(line),s.watch.editor.breakpoints());
            s.watch.editor.setBreakpoints(Set.of());
        });
        switchToSource(Language.JAVA);
    }
    @Test @Order(288) void speedMenusKeepHalfAndThreeQuarterRatesInSync()throws Exception{
        open("binary");
        ui(()->{
            var view=app.current();view.returnDemo();view.pause();view.seek(3);
            layout(1076,529);
            var menu=(ComboBox<?>)view.transport.lookup("#playback-speed");
            assertEquals(List.of("0.25×","0.5×","0.75×","1×","1.5×","2×","4×","8×"),menu.getItems());
            for(double rate:List.of(.5,.75)){
                view.transport.selectSpeed(rate);
                assertEquals(PlaybackRates.label(rate),menu.getValue());
                assertEquals(rate,view.player.speed());
                assertEquals(rate,app.savedSpeed());
                assertEquals(3,view.player.index());
                assertEquals(view.player.frame().line(),view.watch.editor.highlightedLine());
            }
            app.switchTo(AlgoStudio.ScreenMode.COMPARE);
        });
        until(()->app.comparison.ready());
        ui(()->{
            var c=app.comparison;
            c.controls.selectSpeed(.5);assertEquals(.5,app.savedSpeed());
            c.controls.selectSpeed(.75);assertEquals(.75,app.savedSpeed());
            assertEquals("0.75×",((ComboBox<?>)c.controls.lookup("#playback-speed")).getValue());
            c.controls.selectSpeed(1);
            app.switchTo(AlgoStudio.ScreenMode.LEARN);
            app.current().transport.selectSpeed(1);
        });
    }
    @Test @Order(289) void tutorialJumpsAreSpecificToTheLessonAndDoNotFetchPages()throws Exception{
        for(String id:List.of("daily","unique-set","dfs","path-sum-list","linear","upper")){
            open(id);
            ui(()->{
                var s=app.current();s.mode("演示模式");layout(2020,1040);
                var tutorial=cn.algostudio.library.Tutorial.of(id);
                if(tutorial.isPresent()){
                    var b=(Button)s.lookup("#tutorial");
                    assertNotNull(b,id);
                    assertTrue(b.isVisible()&&b.getTooltip().getText().contains(tutorial.get().url()),id);
                    assertTrue(b.getAccessibleText().contains(tutorial.get().title()));
                    assertEquals(2,b.getContextMenu().getItems().size());
                }else assertNull(s.lookup("#tutorial"));
                for(int page:List.of(StudyView.QUESTION,StudyView.GUIDE)){
                    s.pages.getSelectionModel().select(page);layout(1366,768);
                    var btn=(Button)s.lookup(page==StudyView.QUESTION?"#tutorial-question":"#tutorial-reading");
                    assertEquals(tutorial.isPresent(),btn!=null);
                    if(btn!=null)assertEquals(tutorial.orElseThrow().caption(),btn.getText());
                }
                s.mode("默写模式");layout(1366,768);
                assertEquals(tutorial.isPresent(),s.practice.lookup("#tutorial-practice")!=null);
                s.returnDemo();
            });
        }
    }
    @Test @Order(290) void questionCardsUseRealExamplesAcrossLanguages()throws Exception{
        ui(()->{
            app.setTheme("米色");
            var bar=app.sidebar;
            bar.search.clear();
            filter("#course-mode","CodeTop 全榜");
            assertEquals(CodeTop.LIMIT,bar.tree.getItems().size());
            bar.search.setText("ct501");assertEquals(1,bar.tree.getItems().size());
            bar.search.setText("ct"+(CodeTop.LIMIT+1));assertTrue(bar.tree.getItems().isEmpty());
            bar.search.clear();
            filter("#course-mode","按出现次数");
            assertEquals(cn.algostudio.library.Catalog.expected("entries"),bar.tree.getItems().size());
            List<?> all=List.copyOf(bar.tree.getItems());
            bar.search.setText("ct101");assertEquals(List.of(all.get(100)),bar.tree.getItems());
            bar.search.setText("65次");assertEquals(List.of(all.get(100)),bar.tree.getItems());
            bar.search.setText("关联");assertEquals(28,bar.tree.getItems().size());
            bar.search.setText("关联 153 次");assertEquals(1,bar.tree.getItems().size());
            bar.search.setText("未收录");assertEquals(5,bar.tree.getItems().size());
            bar.search.setText("ct43");assertEquals(1,bar.tree.getItems().size());
            bar.search.clear();bar.tree.scrollTo(100);
        });
        open("daily");
        ui(()->{
            var s=app.current();s.returnDemo();s.reset();
        });
        until(()->app.current().ready()&&!app.current().loading);
        ui(()->{
            var s=app.current();s.seek(3);
            s.pages.getSelectionModel().select(StudyView.QUESTION);
        });
        for(var lang:languages){
            switchToSource(lang);
            ui(()->{
                var s=app.current();layout(1500,960);
                assertEquals(StudyView.QUESTION,s.pages.getSelectionModel().getSelectedIndex());
                assertEquals(3,s.player.index());
                assertEquals("每日温度",((Label)s.lookup("#question-title")).getText());
                assertEquals("CodeTop 第 101 名 · 65 次",((Label)s.lookup("#question-frequency")).getText());
                var q=Question.of("daily");
                assertEquals(q.body(),((Label)s.lookup("#question-body")).getText());
                assertEquals(q.exampleNote(),((Label)s.lookup("#question-example")).getText());
                var copied=new ArrayList<String>();
                var v=QuestionPane.create(s,false,copied::add);
                ((Button)v.lookup("#copy-question")).fire();
                ((Button)v.lookup("#copy-input-2")).fire();
                assertEquals(List.of(q.text(s.lesson),Question.show(s.lesson.examples().get(1).input())),copied);
                assertNotNull(s.lookup("#leetcode-question"));
            });
            if(lang==Language.PYTHON)shot("python-question",1500,960,1);
        }
        ui(()->{
            var s=app.current();
            TextCopyChecks.selectPrefix((TextCopy.Selectable)s.lookup("#question-body"),6);
            ((Button)s.lookup("#show-case-2")).fire();
        });
        until(()->app.current().ready()&&!app.current().loading);
        ui(()->{
            var s=app.current();layout(1366,768);
            assertEquals(0,s.pages.getSelectionModel().getSelectedIndex());
            assertEquals(0,s.player.index());
            assertEquals(s.lesson.examples().get(1).expected(),s.player.trace().result());
            assertEquals(s.player.frame().line(),s.watch.editor.highlightedLine());
            s.mode("默写模式");layout(1366,768);
            assertEquals(Question.of("daily").body(),((Label)s.practice.lookup("#question-body")).getText());
            assertNotNull(s.practice.lookup("#copy-question"));assertNull(s.practice.lookup("#show-case-1"));
            s.returnDemo();
        });
        for(String id:List.of("linear","dfs","heap-sort","merge","unique-set")){
            open(id);
            ui(()->{
                var s=app.current();s.returnDemo();s.pages.getSelectionModel().selectFirst();layout(1536,900);
                var f=CodeTopFrequency.of(id);
                var badge=(Label)s.lookup("#codetop-rank");
                assertTrue(badge.isVisible()&&badge.getAccessibleText().contains(f.heading()),id);
                s.pages.getSelectionModel().select(StudyView.QUESTION);layout(1366,768);
                assertEquals(f.heading(),((Label)s.lookup("#question-frequency")).getText());
                s.pages.getSelectionModel().select(StudyView.GUIDE);layout(1366,768);
                assertEquals(f.heading(),((Label)s.lookup("#codetop-guide")).getText());
                s.pages.getSelectionModel().selectFirst();
            });
        }
        ui(()->filter("#course-mode","算法分类"));
        switchToSource(Language.JAVA);
    }
    private void dragWatch(SplitPane split,int dy){
        var grip=split.lookup(".split-pane-divider");
        assertNotNull(grip);
        var b=grip.localToScene(grip.getBoundsInLocal());
        assertTrue(b.getHeight()>=8,"Draggable strip must be visible");
        double x=b.getCenterX(),y=b.getCenterY();
        for(var type:List.of(MouseEvent.MOUSE_PRESSED,MouseEvent.MOUSE_DRAGGED,MouseEvent.MOUSE_RELEASED)){
            double yy=type==MouseEvent.MOUSE_PRESSED?y:y+dy;
            grip.fireEvent(new MouseEvent(type,x,yy,x,yy,MouseButton.PRIMARY,1,false,false,false,false,
                    type!=MouseEvent.MOUSE_RELEASED,false,false,false,false,false,new PickResult(grip,x,yy)));
            layout(1366,768);
        }
    }
    @Test @Order(291) void watchDividerCanDragCollapsePersistAndRestore()throws Exception{
        open("daily");
        ui(()->{var s=app.current();s.returnDemo();s.mode("演示模式");s.resetLayout();s.reset();});
        until(()->app.current().ready()&&!app.current().loading);
        double ratio=fx(()->{
            var s=app.current();s.seek(4);layout(1366,768);
            var watch=s.watch;
            var split=(SplitPane)watch.lookup("#watch-split");
            double initial=watch.inspector.getHeight();
            dragWatch(split,-78);
            assertEquals(initial+78,watch.inspector.getHeight(),4);
            dragWatch(split,31);
            assertEquals(initial+47,watch.inspector.getHeight(),5);
            watch.inspector.getSelectionModel().select(3);
            double position=split.getDividerPositions()[0],original=watch.editor.getHeight();
            ((Button)watch.lookup("#toggle-inspector")).fire();
            layout(1366,768);
            assertEquals(1,split.getItems().size());
            assertTrue(watch.editor.getHeight()>original+120);
            assertTrue(app.store.flag("prefs","watchHidden"));
            assertEquals(position,app.position("watch",0),.005);
            assertEquals(4,s.player.index());
            s.step();
            assertEquals(s.player.frame().line(),watch.editor.highlightedLine());
            return position;
        });
        for(var lang:languages){
            switchToSource(lang);
            ui(()->{
                var s=app.current();layout(1366,768);
                var w=s.watch;
                var pane=(SplitPane)w.lookup("#watch-split");
                assertEquals(1,pane.getItems().size());
                assertEquals(5,s.player.index());
                assertEquals(s.player.frame().line(),w.editor.highlightedLine());
                w.fireEvent(new KeyEvent(KeyEvent.KEY_PRESSED,"","",KeyCode.J,false,true,false,false));
                layout(1366,768);
                assertEquals(2,pane.getItems().size());
                assertEquals(ratio,pane.getDividerPositions()[0],.015);
                assertEquals(3,w.inspector.getSelectionModel().getSelectedIndex());
                assertTrue(((TextArea)w.inspector.getTabs().get(3).getContent()).getText().contains(s.input));
                assertFalse(app.store.flag("prefs","watchHidden"));
                var grip=pane.lookup(".split-pane-divider");
                grip.fireEvent(new MouseEvent(MouseEvent.MOUSE_CLICKED,0,0,0,0,MouseButton.PRIMARY,2,
                        false,false,false,false,false,false,false,false,false,false,new PickResult(grip,0,0)));
                layout(1366,768);
                assertEquals(1,pane.getItems().size());
            });
        }
        open("binary");
        ui(()->{
            layout(1366,768);
            var s=app.current();
            assertEquals(1,((SplitPane)s.watch.lookup("#watch-split")).getItems().size());
            ((Button)s.watch.lookup("#toggle-inspector")).fire();
            layout(1366,768);
            assertFalse(app.store.flag("prefs","watchHidden"));
        });
        open("daily");
        ui(()->{
            var s=app.current();layout(1366,768);
            var split=(SplitPane)s.watch.lookup("#watch-split");
            assertEquals(ratio,split.getDividerPositions()[0],.015,"Reopening another lesson, saved "+app.position("watch",0));
            s.resetLayout();layout(1366,768);
            assertEquals(.68,split.getDividerPositions()[0],.015);
            s.watch.inspector.getSelectionModel().selectFirst();
        });
        switchToSource(Language.JAVA);
    }
    @Test @Order(300) void mouseCopyInReadOnlyText()throws Exception{
        ui(TextCopyChecks::verify);
    }
    @Test @Order(301) void selectLiveCaptionWithoutChangingTheCurrentStep()throws Exception{
        open("binary");
        ui(()->{
            app.setTheme("米色");
            var s=app.current();s.returnDemo();s.pages.getSelectionModel().selectFirst();
            s.runInput("1 2 2 2 4 6 8\n2");
        });
        until(()->app.current().ready()&&!app.current().loading);
        for(var lang:languages){
            switchToSource(lang);
            ui(()->{
                var s=app.current();s.seek(2);layout(1440,900);
                var label=(TextCopy.Selectable)s.explanation;
                assertTrue(label.getText().contains("mid"));
                int end=label.getText().indexOf('。');
                TextCopyChecks.selectPrefix(label,end>0 ? end+1 : 7);
                assertEquals(2,s.player.index());
                assertEquals(s.player.frame().line(),s.watch.editor.highlightedLine());
            });
            if(lang==Language.PYTHON)shot("python-copy",1440,900,1);
            ui(()->{
                var s=app.current();s.seek(3);layout(1440,900);
                assertEquals("",((TextCopy.Selectable)s.explanation).selected());
                assertEquals(s.player.frame().line(),s.watch.editor.highlightedLine());
            });
        }
    }
    @Test @Order(302) void closeTargetsClearAndUndoAreIndependentOfLearningData()throws Exception{
        ui(()->{
            layout(1366,768);
            ((Button)stage.getScene().lookup("#close-all-tabs")).fire();
            assertNull(app.current());
            assertTrue(app.store.flag("prefs","tabsEmpty"));
        });
        open("daily");open("rob-opt");open("binary");
        ui(()->{
            layout(1366,768);
            var docs=(TabPane)stage.getScene().lookup(".documents");
            assertEquals(3,docs.getTabs().size());
            var targets=docs.lookupAll(".tab-close-button").stream().filter(Node::isVisible).toList();
            assertEquals(3,targets.size());
            for(var target:targets){
                var b=target.getBoundsInLocal();
                assertTrue(b.getWidth()>=24&&b.getHeight()>=24&&target.contains(1,1),b.toString());
                assertTrue(target.contains(b.getWidth()-1,b.getHeight()-1));
                assertNotNull(target.lookup(".close-cross"));
                var label=target.getParent().lookup(".tab-label");
                assertNotNull(label);
                assertTrue(label.localToScene(label.getBoundsInLocal()).getMaxX()<=target.localToScene(b).getMinX()+1);
            }
            var left=targets.stream().min(Comparator.comparingDouble(n->n.localToScene(0,0).getX())).orElseThrow();
            var pt=left.localToScene(1,1);
            left.fireEvent(new MouseEvent(MouseEvent.MOUSE_PRESSED,pt.getX(),pt.getY(),pt.getX(),pt.getY(),MouseButton.PRIMARY,
                    1,false,false,false,false,true,false,false,false,false,false,new PickResult(left,pt.getX(),pt.getY())));
            assertEquals(2,docs.getTabs().size());
            assertEquals("binary",app.current().lesson.id());
            assertEquals("rob-opt",((StudyView)docs.getTabs().getFirst().getUserData()).lesson.id());
        });
        for(String id:List.of("unique","reverse","reverse-between","avl","fenwick","dijkstra","lru","daily"))open(id);
        ui(()->{
            layout(870,500);
            var docs=(TabPane)stage.getScene().lookup(".documents");
            var close=(Button)stage.getScene().lookup("#close-all-tabs");
            assertEquals(10,docs.getTabs().size());
            assertTrue(docs.localToScene(docs.getBoundsInLocal()).getMaxX()<=close.localToScene(0,0).getX());
            assertTrue(close.isVisible()&&close.getWidth()>=70);
            var s=app.current();s.runFromStart(s.lesson.examples().getFirst().input());
        });
        until(()->app.current().ready()&&!app.current().loading);
        List<String> order=fx(()->{
            var s=app.current();s.seek(4);
            s.pendingNote="保留笔记";
            s.mode("默写模式");s.practice.editor.setCode("// 保留草稿");
            var docs=(TabPane)stage.getScene().lookup(".documents");
            var ids=docs.getTabs().stream().map(Tab::getText).toList();
            ((Button)stage.getScene().lookup("#close-all-tabs")).fire();
            layout(1366,768);
            assertNull(app.current());assertTrue(docs.getTabs().isEmpty());
            assertTrue(s.closed&&app.store.flag("prefs","tabsEmpty"));
            assertEquals("保留笔记",app.store.get("notes","daily"));
            assertEquals("// 保留草稿",app.store.get("draft",s.languageKey()));
            assertTrue(stage.getScene().lookup("#empty-courses").isVisible());
            return ids;
        });
        shot("tabs-cleared",1366,768,1);
        ui(()->((Button)stage.getScene().lookup("#restore-tabs")).fire());
        until(()->app.current()!=null&&app.current().ready()&&!app.current().loading);
        ui(()->{
            layout(1366,768);
            assertFalse(app.store.flag("prefs","tabsEmpty"));
            var docs=(TabPane)stage.getScene().lookup(".documents");
            assertEquals(order,docs.getTabs().stream().map(Tab::getText).toList());
            assertEquals("daily",app.current().lesson.id());
            assertEquals(4,app.current().player.index());
            assertEquals(app.current().player.frame().line(),app.current().watch.editor.highlightedLine());
            assertEquals("保留笔记",app.store.get("notes","daily"));
        });
    }
    private ListCell<?> headerAt(int index){
        layout(1366,768);
        var cell=app.sidebar.tree.lookupAll(".list-cell").stream()
                .filter(n->n instanceof ListCell<?> c && !c.isEmpty() && c.getIndex()==index)
                .map(n->(ListCell<?>)n).findFirst().orElseThrow(()->new AssertionError("Missing header "+index+
                        " in "+app.sidebar.tree.lookupAll(".list-cell").stream().filter(n->n instanceof ListCell<?>)
                        .map(n->((ListCell<?>)n).getIndex()).toList()));
        assertTrue(cell.getPseudoClassStates().contains(javafx.css.PseudoClass.getPseudoClass("group")));
        return cell;
    }
    private void headerClick(int index,int part,MouseButton button,int clicks,boolean still){
        ListCell<?> cell=headerAt(index);
        Node node=part<0?cell:((javafx.scene.layout.HBox)cell.getGraphic()).getChildren().get(part);
        var b=node.localToScene(node.getBoundsInLocal());
        double x=part<0?b.getMaxX()-4:b.getCenterX(), y=b.getCenterY();
        for(var type:List.of(MouseEvent.MOUSE_PRESSED,MouseEvent.MOUSE_RELEASED,MouseEvent.MOUSE_CLICKED)){
            boolean pressed=type==MouseEvent.MOUSE_PRESSED;
            node.fireEvent(new MouseEvent(type,x,y,x,y,button,clicks,false,false,false,false,
                    pressed&&button==MouseButton.PRIMARY,false,pressed&&button==MouseButton.SECONDARY,
                    false,false,still,new PickResult(node,x,y)));
        }
        layout(1366,768);
    }
    private void headerKey(KeyCode code){
        app.sidebar.tree.fireEvent(new KeyEvent(KeyEvent.KEY_PRESSED,"","",code,false,false,false,false));
        layout(1366,768);
    }
    @Test @Order(303) void sidebarRepeatClickOnMathKeepsLessonAndScrollPosition()throws Exception{
        open("binary");
        ui(()->{
            var bar=app.sidebar;
            bar.search.clear();filter("#course-mode","算法分类");
            var tree=bar.tree;
            if(tree.getScene()==null)app.toggleSidebar();
            var lesson=app.current();
            lesson.seek(3);
            layout(1366,768);
            var frame=lesson.player.frame();
            int before=tree.getItems().size(), math=before-1;
            tree.scrollTo(math);
            var cell=headerAt(math);
            assertTrue(cell.getAccessibleText().startsWith("数学，"));
            assertTrue(cell.getAccessibleText().endsWith("已收起"));
            var line=(javafx.scene.layout.HBox)cell.getGraphic();
            int n=Integer.parseInt(((Label)line.getChildren().get(2)).getText());
            assertTrue(n>0);
            for(int part:new int[]{1,0,2,-1}){
                headerClick(math,part,MouseButton.PRIMARY,1,true);
                assertEquals(before+n,tree.getItems().size());
                assertTrue(headerAt(math).getAccessibleText().endsWith("已展开"));
                // A reader may first scroll to the last exercise in the group.
                if(part==0){
                    tree.scrollTo(before+n-1);layout(1366,768);
                    var fold=(Button)bar.lookup("#fold-current-group");
                    assertTrue(fold.isVisible());
                    assertEquals("收起 数学",fold.getAccessibleText());
                    fold.fire();layout(1366,768);
                    assertFalse(fold.isVisible());
                }else headerClick(math,part,MouseButton.PRIMARY,2,true);
                assertEquals(before,tree.getItems().size());
                var collapsed=headerAt(math);
                assertTrue(collapsed.getAccessibleText().endsWith("已收起"));
                var bounds=tree.sceneToLocal(collapsed.localToScene(collapsed.getLayoutBounds()));
                assertTrue(bounds.getMinY()>=-.5 && bounds.getMaxY()<=tree.getHeight()+.5,
                        "Last heading slipped off screen: "+bounds);
            }
            headerClick(math,1,MouseButton.SECONDARY,1,true);
            headerClick(math,1,MouseButton.PRIMARY,1,false);
            assertEquals(before,tree.getItems().size());
            tree.scrollTo(0);
            headerClick(0,1,MouseButton.PRIMARY,1,true);
            assertEquals(before-Catalog.STARS.size(),tree.getItems().size());
            headerKey(KeyCode.SPACE);
            assertFalse(lesson.player.playing());
            assertEquals(before,tree.getItems().size());
            headerKey(KeyCode.LEFT);headerKey(KeyCode.LEFT);
            assertEquals(before-Catalog.STARS.size(),tree.getItems().size());
            headerKey(KeyCode.RIGHT);headerKey(KeyCode.RIGHT);
            assertEquals(before,tree.getItems().size());
            assertSame(lesson,app.current());
            assertEquals(frame,lesson.player.frame());
            assertEquals(3,lesson.player.index());
        });
    }
    @Test @Order(304) void groupedSearchCanFoldAgainWithoutLosingOtherGroups()throws Exception{
        ui(()->{
            var bar=app.sidebar;
            var lesson=app.current();
            var frame=lesson.player.frame();
            filter("#course-mode","按最优解分类");
            bar.tree.scrollTo(0);layout(1366,768);
            var initial=List.copyOf((List<?>)bar.tree.getItems());
            headerClick(0,1,MouseButton.PRIMARY,1,true);
            assertNotEquals(initial,bar.tree.getItems());
            headerClick(0,0,MouseButton.PRIMARY,1,true);
            assertEquals(initial,bar.tree.getItems());
            bar.search.setText("ct20");layout(1366,768);
            assertEquals(2,bar.tree.getItems().size());
            headerClick(0,1,MouseButton.PRIMARY,1,true);
            assertEquals(1,bar.tree.getItems().size());
            bar.refresh();layout(1366,768);
            assertEquals(1,bar.tree.getItems().size());
            headerClick(0,2,MouseButton.PRIMARY,2,true);
            assertEquals(2,bar.tree.getItems().size());
            headerKey(KeyCode.ENTER);
            assertEquals(1,bar.tree.getItems().size());
            bar.search.setText("ct");layout(1366,768);
            int grouped=CodeTop.LIMIT+(int)CodeTop.all().stream().map(CodeTop.Entry::category).distinct().count();
            assertEquals(grouped,bar.tree.getItems().size());
            headerClick(0,-1,MouseButton.PRIMARY,1,true);
            assertTrue(bar.tree.getItems().size()<grouped);
            assertTrue(headerAt(1).getAccessibleText().endsWith("已展开"));
            bar.search.clear();layout(1366,768);
            assertEquals(initial,bar.tree.getItems());
            assertSame(lesson,app.current());
            assertEquals(frame,lesson.player.frame());
            filter("#course-mode","算法分类");
        });
    }
    private void openRank(int rank,int cap)throws Exception{
        syncScene();
        var entry=cn.algostudio.library.CodeTop.atRank(rank).orElseThrow();
        ui(()->{
            app.switchTo(AlgoStudio.ScreenMode.LEARN);
            if(app.sidebar.tree.getScene()==null)app.toggleSidebar();
            var sidebar=app.sidebar;
            sidebar.search.clear();
            if(cap>CodeTop.TOP_500)filter("#course-mode","CodeTop 全榜");
            else ((Button)sidebar.lookup("#browse-ct"+cap)).fire();
            layout(1440,900);
            assertEquals(cap,sidebar.tree.getItems().size());
            sidebar.search.setText("ct"+rank);
            assertEquals(1,sidebar.tree.getItems().size());
            sidebar.search.getOnAction().handle(new javafx.event.ActionEvent());
            sidebar.search.clear();
            sidebar.tree.scrollTo(Math.max(0,rank-4));
        });
        until(()->app.current().ready()&&!app.current().loading);
        ui(()->{
            var s=app.current();
            assertEquals(entry.lessonId(),s.lesson.id());
            s.returnDemo();s.pages.getSelectionModel().selectFirst();
            layout(1440,900);
            assertTrue(((Label)s.lookup("#codetop-rank")).getText().contains(entry.frequency()+" 次"));
            assertTrue(((MenuButton)s.lookup("#method-select")).getText().contains("最优解"));
            assertEquals(entry.methods().size(),((MenuButton)s.lookup("#method-select")).getItems().size());
            assertTrue(s.lookup("#leetcode").isVisible());
            assertEquals(s.player.frame().line(),s.watch.editor.highlightedLine());
        });
    }
    @Test @Order(305) void expandedRanksOpenAndKeepStateInAllLanguages()throws Exception{
        for(int rank:List.of(300,301,339,494,500,501,703,772,1000,1100,1136,1149,1151,1160)){
            if(rank>CodeTop.LIMIT)continue;
            var entry=cn.algostudio.library.CodeTop.atRank(rank).orElseThrow();
            openRank(rank,rank<=300?300:rank<=500?500:CodeTop.LIMIT);
            var example=entry.lesson().examples().getFirst();
            ui(()->app.current().runFromStart(example.input()));
            until(()->app.current().ready()&&!app.current().loading);
            int at=fx(()->{
                var trace=app.current().player.trace();
                if(rank==1000){
                    // Stop on the first item of the second group, just after writing a[3].
                    for(int i=0;i<trace.size();i++)for(var lane:trace.at(i).board().lanes())
                        if(lane.name().equals("a")&&Integer.valueOf(3).equals(lane.pointers().get("p")))
                            return i;
                    throw new AssertionError("Missing output cursor at 3");
                }
                return trace.size()/2;
            });
            ui(()->app.current().seek(at));
            for(Language lang:languages){
                switchToSource(lang);
                ui(()->{
                    var s=app.current();
                    layout(1440,900);
                    assertEquals(at,s.player.index());
                    assertEquals(s.player.frame().line(),s.watch.editor.highlightedLine());
                    assertEquals(example.input(),s.input);
                    assertEquals(example.expected(),s.player.trace().result());
                    assertEquals(lang,s.language);
                    assertEquals(entry.lessonId(),s.lesson.id());
                    if(rank==1000){
                        var a=s.player.frame().board().lanes().stream().filter(l->l.name().equals("a")).findFirst().orElseThrow();
                        assertEquals(3,a.pointers().get("p"));
                        assertEquals(List.of("2","2","2","1"),a.values().subList(0,4));
                    }
                    if(rank==1160){
                        // First child in the binary tree. Its stable local number precedes the value.
                        assertEquals("#1 · 3",s.player.frame().vars().get("cur"));
                    }
                    if(rank==1149){
                        var bars=(Button)s.lookup("#chart-toggle");
                        assertTrue(bars.isVisible());
                        // Disable bars in the first language and preserve that choice on each switch.
                        assertEquals(lang==languages.getFirst(),bars.getStyleClass().contains("selected-icon"));
                        if(lang==languages.getFirst())bars.fire();
                        assertFalse(bars.getStyleClass().contains("selected-icon"));
                        assertEquals(at,s.player.index());
                    }
                });
                if(lang.ordinal()==rank%3){
                    ui(()->app.setTheme(switch(rank){case 300,494 -> "黑色";case 500 -> "米色";default -> "白色";}));
                    shot("codetop-"+rank,1536,930,1);
                }
            }
            var other=entry.methods().getLast();
            ui(()->{
                var menu=(MenuButton)app.current().lookup("#method-select");
                menu.getItems().stream().filter(m->("solve-"+other.id()).equals(m.getId())).findFirst().orElseThrow().fire();
            });
            until(()->app.current().ready()&&!app.current().loading&&other.id().equals(app.current().lesson.id()));
            ui(()->{
                var s=app.current();layout(1440,900);
                assertEquals(0,s.player.index());
                assertEquals(languages.getLast(),s.language);
                assertEquals(example.input(),s.input);
                assertEquals(example.expected(),s.player.trace().result());
                assertEquals(s.player.frame().line(),s.watch.editor.highlightedLine());
                s.pages.getSelectionModel().select(StudyView.GUIDE);layout(1440,900);
                assertTrue(((Label)s.lookup("#method-reason")).getText().contains(entry.rationale()));
                s.pages.getSelectionModel().select(StudyView.QUESTION);layout(1440,900);
                assertEquals(entry.title(),((Label)s.lookup("#question-title")).getText());
                assertEquals(entry.heading(),((Label)s.lookup("#question-frequency")).getText());
                s.pages.getSelectionModel().selectFirst();
            });
        }
        switchToSource(false);
        ui(()->filter("#course-mode","算法分类"));
    }
    @Test @Order(306) void sqlReferenceFollowsMethodAndStaysOutOfPracticePrompts()throws Exception{
        int queries=0;
        for(var entry:CodeTop.all()){
            if(Question.of(entry.lessonId()).companionSql().isEmpty())continue;
            openRank(entry.rank(),entry.rank()<=500?500:CodeTop.LIMIT);
            verifySqlMethods(entry);
            queries+=entry.methods().size();
        }
        assertEquals(Catalog.all().stream().filter(l->Question.of(l.id()).companionSql().isPresent()).count(),queries);
        assertTrue(queries>=2);
        switchToSource(false);
        ui(()->filter("#course-mode","算法分类"));
    }
    @Test @Order(307) void practiceAcceptsOptimalAlternativesAndRejectsSmallerSubsets()throws Exception{
        Assumptions.assumeTrue(nativeEnabled);
        openRank(937,CodeTop.LIMIT);
        switchToSource(Language.PYTHON);
        var key=fx(()->app.current().languageKey());
        String id=fx(()->app.current().lesson.id());
        long misses=fx(()->app.store.number("miss",id,0));
        long before=fx(()->app.store.number("solvedByLanguage",key,0));
        ui(()->{
            var s=app.current();
            s.mode("默写模式");
            // Take the lexicographically last optimum. On 1 2 3 this prints [1, 3].
            s.practice.editor.setCode("""
                from itertools import combinations
                a = sorted(map(int, input().split()))
                print(list(max((v for k in range(1, len(a)+1) for v in combinations(a,k)
                                if all(y % x == 0 for x,y in combinations(v,2))),
                               key=lambda v: (len(v),v))))
                """);
            s.practice.run();
        });
        until(()->!app.current().practice.running());
        ui(()->{
            assertEquals(before+1,app.store.number("solvedByLanguage",key,0),
                    ()->app.store.get("error",id+"#"+(misses+1)));
            assertEquals(misses,app.store.number("miss",id,0));
            var s=app.current();
            s.practice.editor.setCode("print([min(map(int, input().split()))])\n");
            s.practice.run();
        });
        until(()->!app.current().practice.running());
        ui(()->{
            assertEquals(before+1,app.store.number("solvedByLanguage",key,0));
            assertEquals(misses+1,app.store.number("miss",id,0));
            assertTrue(app.store.get("error",id+"#"+(misses+1)).contains("参考输出"));
            app.current().returnDemo();
        });
        switchToSource(false);
        ui(()->filter("#course-mode","算法分类"));
    }
    @Test @Order(308) void rangeEditsSurviveMethodAndLanguageSwitches()throws Exception{
        openRank(1151,CodeTop.LIMIT);
        String input="2147483647 ".repeat(31)+"2147483647\n0 0 31;1 31 -2147483648;0 30 31;0 31 31";
        String expected=List.of(32L*Integer.MAX_VALUE,-1L,(long)Integer.MIN_VALUE).toString();
        ui(()->app.current().runFromStart(input));
        until(()->app.current().ready()&&!app.current().loading&&input.equals(app.current().input));
        for(String method:List.of("fenwick","segment-tree","fenwick")){
            if(!fx(()->method.equals(app.current().lesson.id()))){
                ui(()->app.current().switchMethod(method));
                until(()->app.current().ready()&&!app.current().loading&&method.equals(app.current().lesson.id()));
            }
            for(Language lang:languages){
                switchToSource(lang);
                ui(()->{
                    var view=app.current();
                    assertEquals(input,view.input);
                    assertEquals(method,view.lesson.id());
                    assertEquals(lang,view.language);
                    assertEquals(expected,view.player.trace().result());
                    assertEquals(view.player.frame().line(),view.watch.editor.highlightedLine());
                });
            }
        }
        switchToSource(false);
        ui(()->filter("#course-mode","算法分类"));
    }
    @Test @Order(309) void wrappedReturnAtEndOfFileIsFullyVisibleOnFirstLayout()throws Exception{
        for(String id:List.of("build-tree-stack","three-sum")){
            boolean cpp=id.equals("three-sum");
            if(cpp&&!nativeEnabled)continue;
            open(id);
            switchToSource(cpp);
            ui(()->app.current().runFromStart(Catalog.get(id).examples().getFirst().input()));
            until(()->app.current().ready()&&!app.current().loading);
            ui(()->{
                var view=app.current();
                var editor=view.watch.editor;
                int w=cpp?1076:894, h=cpp?529:427;
                editor.setWrapText(true);
                layout(w,h);
                view.resetLayout();
                layout(w,h);
                var area=(org.fxmisc.richtext.CodeArea)editor.lookup(".code-area");
                int end=view.player.trace().size()-1;
                assertTrue(end>2);
                int target=view.player.trace().at(end-1).line();
                assertTrue(target-view.player.trace().at(end-2).line()>3,id+" needs a page jump");
                for(boolean reduced:List.of(false,true)){
                    editor.setReduced(reduced);
                    for(int step:new int[]{0,end-2,end-1,end,0,end-2,end-1}){
                        view.seek(step);
                        var root=stage.getScene().getRoot();
                        root.applyCss();
                        root.layout();
                        int line=view.player.frame().line();
                        String point=id+" #"+(step+1)+" L"+line;
                        assertEquals(line,editor.highlightedLine(),point);
                        assertTrue(area.allParToVisibleParIndex(line-1).isPresent(),point);
                        var number=area.getParagraphGraphic(line-1);
                        assertTrue(number.getStyleClass().contains("j-gutter-active"),point);
                        var row=number.getParent();
                        var bounds=area.sceneToLocal(row.localToScene(row.getLayoutBounds()));
                        assertTrue(bounds.getHeight()>0 && bounds.getMinY()>=-.5
                                && bounds.getMaxY()<=Math.max(bounds.getHeight(),area.getHeight())+.5,
                                point+" "+bounds+" in "+area.getHeight());
                    }
                }
                editor.setReduced(app.reduced);
            });
        }
        switchToSource(false);
    }
    private void verifySqlMethods(CodeTop.Entry entry)throws Exception{
        var seen=new HashSet<String>();
        for(var method:entry.methods()){
            ui(()->app.current().switchMethod(method.id()));
            until(()->app.current().ready()&&!app.current().loading&&method.id().equals(app.current().lesson.id()));
            String query=Question.of(method.id()).companionSql().orElseThrow();
            assertTrue(seen.add(query));
            for(Language lang:languages){
                switchToSource(lang);
                ui(()->{
                    var s=app.current();
                    s.pages.getSelectionModel().select(StudyView.QUESTION);layout(1536,930);
                    var panel=(TitledPane)s.lookup("#reference-sql-panel");
                    assertNotNull(panel);
                    assertFalse(panel.isExpanded());
                    panel.setExpanded(true);layout(1536,930);
                    assertEquals(query,((Label)panel.getContent().lookup("#reference-sql")).getText());
                    var note=((Label)panel.getContent().lookup("#reference-sql-note")).getText();
                    assertTrue(note.contains("SQLite"));
                    Question.of(method.id()).sqlNotice().ifPresent(message->assertEquals(message,note));
                    var copied=new ArrayList<String>();
                    var card=QuestionPane.create(s,false,copied::add);
                    var standalone=(TitledPane)card.lookup("#reference-sql-panel");
                    ((Button)standalone.getContent().lookup("#copy-sql")).fire();
                    assertEquals(List.of(query),copied);
                    ((Button)card.lookup("#copy-question")).fire();
                    assertFalse(copied.getLast().contains(query));
                    assertNull(QuestionPane.create(s,true,copied::add).lookup("#reference-sql-panel"));
                    panel.setExpanded(false);
                    s.pages.getSelectionModel().selectFirst();
                });
            }
        }
        assertEquals(entry.methods().size(),seen.size());
    }
    @AfterAll void shutdown()throws Exception{
        if(app!=null)fx(()->{app.stop();return null;});
        Platform.exit();
        assertTrue(errors.isEmpty(),errors.toString());
    }
}
