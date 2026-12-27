package cn.algostudio.desktop;

import cn.algostudio.core.*;
import cn.algostudio.library.Catalog;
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
        ui(()->{app.current().pages.getSelectionModel().select(1);});
        shot("guide",1366,768,1);
        ui(()->{app.setTheme("米色");assertTrue(app.beige);assertTrue(app.light);
            assertEquals("米色",app.store.get("prefs","theme"));app.current().pages.getSelectionModel().selectFirst();});
        shot("beige",1440,900,1);
        ui(()->app.current().pages.getSelectionModel().select(3));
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
        System.out.print(report);
        if(capture)Files.writeString(folder.resolve("pulses.txt"),report);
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
            s.watch.mode.getSelectionModel().select(1);s.watch.language.getItems().get(1).fire();assertTrue(app.cpp);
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
        boolean nativeEnabled=System.getProperty("algostudio.cpp.runner")!=null;
        ui(()->{app.switchTo(AlgoStudio.ScreenMode.COMPARE);app.comparison.showSources(true);});
        for(boolean cpp:nativeEnabled?new boolean[]{false,true}:new boolean[]{false}){
            ui(()->app.switchLanguage(cpp));
            for(int i=0;i<Comparison.PAIRS.size();i++){
                int choice=i;Comparison.Pair pair=Comparison.PAIRS.get(i);
                ui(()->app.comparison.choose(choice));
                until(()->app.comparison.ready());
                ui(()->{
                    var cmp=app.comparison;
                    var a=cmp.result(true);var b=cmp.result(false);
                    assertEquals(cpp,cmp.source(true).isCpp());
                    assertEquals(cpp,cmp.source(false).isCpp());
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
                if(choice==0&&!cpp)shot("compare-code",1600,960,1);
                if(choice==4&&cpp)shot("cpp-graphs",1620,980,1);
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
        boolean nativeEnabled=System.getProperty("algostudio.cpp.runner")!=null;
        for(boolean cpp:nativeEnabled?new boolean[]{false,true}:new boolean[]{false}){
            ui(()->{app.switchLanguage(cpp);app.setTheme(cpp?"米色":"黑色");});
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
            if(cpp)shot("cpp-hash-editor",1536,920,1);
            if(nativeEnabled){
                String script=fx(()->app.current().input);
                for(boolean target:new boolean[]{!cpp,cpp}){
                    ui(()->app.current().watch.language.getItems().get(target?1:0).fire());
                    until(()->app.current().ready()&&!app.current().loading);
                    ui(()->{
                        var s=app.current();assertEquals(target,s.cpp);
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
            if(!cpp)shot("heap-editor",1520,920,1);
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
        for(boolean cpp:new boolean[]{true,false}){
            ui(()->app.switchLanguage(cpp));
            until(()->app.comparison.ready());
            ui(()->{
                var c=app.comparison;
                assertEquals(cpp,c.source(true).isCpp());
                assertEquals(12,c.index());
                assertEquals(c.result(false).at(12).line(),c.source(false).highlightedLine());
                assertEquals(cpp?Set.of():Set.of(line),c.source(false).breakpoints());
                assertEquals(!cpp,c.controls.markerSegments()>0);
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
            app.sidebar.search.setText("时间戳");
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
        ui(()->app.current().watch.language.getItems().get(cpp?1:0).fire());
        until(()->app.current().cpp==cpp&&app.current().ready()&&!app.current().loading);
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
        switchToSource(true);
        ui(()->{
            var s=app.current();assertEquals(at,s.player.index());assertTrue(s.player.predicting());
            assertNotNull(s.player.question(),"A language switch must keep the same prediction");
            TextField field=(TextField)s.lookup("#quiz-answer");assertNotNull(field);assertEquals("2",field.getText());
            field.getOnAction().handle(new javafx.event.ActionEvent());
            assertEquals(right+1,app.store.number("quiz","binary",0));assertNull(s.player.question());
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
        for(boolean cpp:List.of(true,false)){
            int expected=fx(()->{
                var s=app.current();
                var pos=cn.algostudio.library.CppCatalog.sourcePosition(s.lesson.id(),s.player.trace(),step);
                int line=cpp?pos.cppLine():pos.javaLine();
                s.watch.language.getItems().get(cpp?1:0).fire();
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
            until(()->app.current().cpp==cpp&&app.current().ready()&&!app.current().loading);
            ui(()->{
                var s=app.current();assertEquals(step.intValue(),s.player.index());
                assertEquals(expected,s.player.frame().line());
                assertEquals(expected,s.watch.editor.highlightedLine());
            });
        }
    }
    @AfterAll void shutdown()throws Exception{
        if(app!=null)fx(()->{app.stop();return null;});
        Platform.exit();
        assertTrue(errors.isEmpty(),errors.toString());
    }
}
