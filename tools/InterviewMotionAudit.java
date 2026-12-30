package cn.algostudio.desktop;

import javafx.application.Platform;
import javafx.animation.AnimationTimer;
import javafx.scene.control.*;
import javafx.scene.input.*;
import javafx.scene.layout.Region;
import javafx.stage.Stage;
import org.fxmisc.richtext.CodeArea;
import java.nio.file.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.AtomicReference;

/** Sample real JavaFX pulses in the interview view and re-open an isolated learning profile. */
public final class InterviewMotionAudit {
    static AlgoStudio app;
    static InterviewView view;
    static Region root;
    static final AtomicReference<Throwable> crash=new AtomicReference<>();
    static final StringBuilder report=new StringBuilder("id\tstart_line\tend_line\tpositions\telapsed_ms\tresult\n");
    static void verify(boolean ok,String what){
        if(!ok)throw new AssertionError(what);
        if(crash.get()!=null)throw new AssertionError("FX",crash.get());
    }
    static <T>T fx(Callable<T> task)throws Exception{
        var f=new FutureTask<>(task); Platform.runLater(f);return f.get(30,TimeUnit.SECONDS);
    }
    static void layout(){
        root.applyCss();root.layout();root.layout();
    }
    static void button(String id){
        ((Button)root.lookup("#interview-"+id)).fire();
        layout();
    }
    static void open(){
        app=new AlgoStudio();app.init();
        Stage s=new Stage();app.create(s,false);
        root=(Region)s.getScene().getRoot();root.setPrefSize(1320,830);root.resize(1320,830);layout();
        app.reduced=false;app.setTheme("米色");
        ((Button)root.lookup("#nav-interview")).fire();
        layout();view=app.interview;
    }
    static CodeArea area(){return (CodeArea)view.editor.lookup(".code-area");}
    static Region band(){return (Region)area().lookup(".j-execution-slide");}
    static void clickLine(int line){
        var label=area().getParagraphGraphic(line-1);
        verify(label!=null&&label.getParent()!=null,"missing gutter L"+line);
        label.fireEvent(new MouseEvent(MouseEvent.MOUSE_PRESSED,4,4,4,4,MouseButton.PRIMARY,1,false,false,false,false,true,false,false,false,false,false,null));
        layout();
    }
    static CompletableFuture<String> move(int step,boolean byGutter){
        var future=new CompletableFuture<String>();
        var bar=band();
        int before=view.editor.highlightedLine(),line=view.lesson().steps().get(step).line();
        String tag=view.lesson().id()+" L"+before+"->L"+line;
        verify(!bar.isVisible(),tag+" previous");
        if(byGutter)clickLine(line);else{view.seek(step);layout();}
        verify(view.position()==step&&view.editor.highlightedLine()==line,tag+" target");
        verify(view.editor.breakpoints().isEmpty(),tag+" created a breakpoint");
        verify(bar.isVisible(),tag+" no animating band");
        var timer=new AnimationTimer(){
            long first;
            Set<Long> positions=new HashSet<>();
            public void handle(long now){
                try{
                    if(first==0)first=now;
                    double ms=(now-first)/1e6;
                    if(bar.isVisible()){
                        verify(ms<1300,tag+" too slow");
                        positions.add(Math.round(bar.getLayoutY()*10));
                    }else{
                        stop();layout();
                        verify(positions.size()>=3,tag+" no intermediate frames: "+positions.size());
                        verify(area().allParToVisibleParIndex(line-1).isPresent(),tag+" off screen");
                        verify(area().getParagraph(line-1).getParagraphStyle().contains("j-active"),tag+" final row");
                        verify(area().getParagraphGraphic(line-1).getStyleClass().contains("j-gutter-active"),tag+" gutter not active");
                        report.append(view.lesson().id()+"\t"+before+"\t"+line+"\t"+positions.size()+"\t"+Math.round(ms)+"\tPASS\n");
                        future.complete("PASS "+tag+" "+positions.size()+" intermediate positions in "+Math.round(ms)+" ms");
                    }
                }catch(Throwable e){stop();future.completeExceptionally(e);}
            }
        };
        timer.start();return future;
    }
    static void play()throws Exception{
        var wait=fx(()->{
            var rate=(ComboBox<?>)view.lookup("#interview-rate");
            verify(rate.getItems().containsAll(List.of("0.5×","0.75×","1×","1.5×","2×","4×")),"rates");
            rate.getSelectionModel().select(rate.getItems().indexOf("4×"));button("play");verify(view.playing(),"play");
            var result=new CompletableFuture<Boolean>();
            int start=view.position();
            var timer=new AnimationTimer(){
                long first;
                public void handle(long now){
                    if(first==0)first=now;
                    if(view.position()!=start||now-first>3300000000L){
                        stop();
                        long millis=(now-first)/1000000L;
                        boolean moved=view.position()==start+1;
                        System.out.println("Clock 4x "+millis+" ms, step "+(view.position()+1));
                        button("play");
                        result.complete(millis>850&&millis<3000&&moved&&!view.playing());
                    }
                }
            };timer.start();return result;
        });verify(wait.get(8,TimeUnit.SECONDS),"4x pacing and pause");
    }
    public static void main(String[] args)throws Exception{
        Path out=Path.of(args[0]).toAbsolutePath();
        Files.createDirectories(out.getParent());
        System.setProperty("algostudio.home",Files.createTempDirectory(out.getParent(),"play-").toString());
        Platform.startup(()->{
            Platform.setImplicitExit(false);
            Thread.currentThread().setUncaughtExceptionHandler((t,e)->crash.compareAndSet(null,e));
        });
        try{
            fx(()->{open();return null;});
            for(String section:List.of("backend","sql","transaction","oral")){
                fx(()->{button(section);view.seek(0);layout();return null;});
                for(int dest:new int[]{1,2,0}){
                    boolean byGutter=section.equals("sql")&&dest>0;
                    System.out.println(fx(()->move(dest,byGutter)).get(5,TimeUnit.SECONDS));
                }
            }
            fx(()->{button("query");return null;});
            play();
            fx(()->{
                app.reduced=true;view.theme();view.seek(3);layout();
                verify(!band().isVisible()&&view.editor.highlightedLine()==5,"reduced mode");
                button("done");button("review");((TextArea)view.lookup("#interview-draft")).setText("SELECT 1;\n-- 本机测试");
                app.stop();return null;
            });
            fx(()->{
                open();
                verify(view.lesson().id().equals("q01")&&view.position()==3,"lesson and step after restart");
                verify(app.store.flag("interview-done","q01"),"done after restart");
                verify(((ComboBox<?>)view.lookup("#interview-rate")).getValue().equals("4×"),"speed saved");
                button("review");verify(view.exportText().equals("SELECT 1;\n-- 本机测试"),"draft after restart");
                button("backend");button("review");verify(view.exportText().isEmpty(),"independent draft");
                return null;
            });
            Files.writeString(out,report);
            System.out.println("PASS playback, reduced mode, 12 slides, gutter clicks, separate drafts, profile round-trip");
        }finally{
            try{fx(()->{if(app!=null)app.stop();return null;});}finally{Platform.exit();}
        }
    }
}
