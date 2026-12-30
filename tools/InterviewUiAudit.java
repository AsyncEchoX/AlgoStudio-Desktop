package cn.algostudio.desktop;
import javafx.application.Platform;
import javafx.scene.*;
import javafx.scene.control.*;
import javafx.scene.image.WritableImage;
import javafx.scene.layout.Region;
import javafx.geometry.Rectangle2D;
import javafx.stage.Stage;
import java.nio.file.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.AtomicReference;

/** Offline regression for every guided step. The test never shows a native window or accesses the user's profile. */
public final class InterviewUiAudit {
    private static final AtomicReference<Throwable> uncaught=new AtomicReference<>();
    private static AlgoStudio app;
    private static InterviewView view;
    private static Region root;
    private static double width=1320,height=790;
    private static int visited,questions;
    private static void check(boolean condition,String message){
        if(!condition)throw new AssertionError(message);
        if(uncaught.get()!=null)throw new AssertionError("JavaFX event",uncaught.get());
    }
    private static void ui(Runnable job)throws Exception{
        var f=new FutureTask<>(job,null);Platform.runLater(f);f.get(45,TimeUnit.SECONDS);
    }
    private static void layout(){
        root.setMinSize(0,0);root.setPrefSize(width,height);root.resize(width,height);
        root.applyCss();root.layout();root.applyCss();root.layout();
    }
    private static void sync(){
        layout();
        var params=new SnapshotParameters();params.setViewport(new Rectangle2D(0,0,2,2));
        root.snapshot(params,new WritableImage(2,2));
    }
    private static Node node(String id){
        Node n=root.lookup("#"+id);check(n!=null,"missing #"+id);return n;
    }
    private static void click(String id){((Button)node("interview-"+id)).fire();}
    private static ListView<?> list(){return (ListView<?>)node("interview-list");}
    private static void begin(){
        app=new AlgoStudio();app.init();
        var stage=new Stage();app.create(stage,false);
        root=(Region)stage.getScene().getRoot();
        app.reduced=true;layout();
        var previous=app.current();
        var language=app.language;
        ((Button)node("nav-interview")).fire();view=app.interview;layout();
        check(previous==app.current()&&language==app.language,"course tab or language changed");
        check(!node("language").isVisible(),"compiler language shown in interview");
    }
    private static void select(InterviewLesson lesson){
        if(lesson.sql())click("sql");else click("backend");
        if(lesson.sql())click(lesson.track().name().toLowerCase(Locale.ROOT));
        int expected=switch(lesson.track()){
            case BACKEND->21;case QUERY->26;case TRANSACTION->7;case ORAL->15;
        };
        check(list().getItems().size()==expected,"list "+lesson.id());
        int index=Integer.parseInt(lesson.number())-1;
        list().getSelectionModel().select(index);list().scrollTo(index);
        check(view.lesson().equals(lesson),"select "+lesson.id());
    }
    private static void audit(InterviewLesson lesson,int number,StringBuilder report){
        String id=lesson.id();
        int n=number%3;
        width=new int[]{1320,1024,850}[n];height=new int[]{790,648,465}[n];
        app.setTheme(List.of("黑色","白色","米色").get(n));
        select(lesson);layout();
        view.seek(0);layout();
        var code=lesson.code().lines().toList();
        check(view.editor.getCode().equals(lesson.code())&&!view.editor.isEditable(),id+" code");
        check(view.editor.getWidth()>230&&view.editor.getHeight()>75,id+" editor bounds");
        check(lesson.prompt().length()>5&&!lesson.recall().isEmpty(),id+" text");
        for(var link:lesson.related())check(InterviewLesson.find(link)!=null,id+" link "+link);
        for(int i=0;i<lesson.steps().size();i++){
            if(i!=0)click("next");layout();
            var s=lesson.steps().get(i);
            String who=id+" step "+i;
            check(view.position()==i&&s.line()==view.editor.highlightedLine(),who+" highlight");
            check(!code.get(s.line()-1).isBlank(),who+" blank line");
            check(((Label)node("interview-step-title")).getText().equals(s.title()),who+" heading");
            check(((Label)node("interview-explanation")).getText().equals(s.text()),who+" explanation");
            check(!s.title().isBlank()&&!s.text().isBlank(),who+" empty text");
            if(lesson.track()==InterviewLesson.Track.QUERY){
                check(s.grids().size()==2&&lesson.sources().size()>0,who+" datasets");
                for(int k=0;k<2;k++){
                    if(k==1){click("sample");layout();}
                    var grid=s.grid(k);var table=(TableView<?>)view.lookup(".interview-grid");
                    check(table!=null&&table.getItems().equals(grid.rows()),who+" table content "+k);
                    check(table.getColumns().size()==grid.columns().size()&&grid.rows().stream()
                        .allMatch(row->row.size()==grid.columns().size()),who+" dimensions");
                    check(view.editor.highlightedLine()==s.line()&&view.position()==i,who+" changed while switching sample");
                }
                click("sample-a");layout();
            } else if(lesson.track()!=InterviewLesson.Track.ORAL){
                check(s.picture()!=null&&!s.picture().cards().isEmpty(),who+" diagram");
                check(node("interview-picture").lookupAll(".diagram-card").size()==s.picture().cards().size(),who+" missing cards");
            }
            visited++;
        }
        check(node("interview-next").isDisabled(),id+" last step");
        click("prev");check(view.position()==lesson.steps().size()-2,id+" go back");
        click("first");check(view.position()==0,id+" reset");
        click("notes");layout();
        if(!lesson.sources().isEmpty()){
            click("sample");layout();
            var sections=view.lookupAll(".titled-pane").stream().filter(x->x instanceof TitledPane tp&&tp.getText().contains(" · ")).count();
            check(sections>=lesson.sources().size()+1,id+" input tables");
        }
        click("review");layout();
        var draft=(TextArea)node("interview-draft");draft.setText("fixture-"+id);
        check(view.exportText().equals("fixture-"+id),id+" draft");
        var buttons=view.lookupAll(".button").stream().filter(b->b instanceof Button x&&"查看答案".equals(x.getText())).map(Button.class::cast).toList();
        check(buttons.size()==lesson.recall().size(),id+" self test");
        for(var b:buttons){b.fire();check(b.getText().equals("收起答案"),id+" reveal");b.fire();questions++;}
        click("reference");layout();
        check(view.exportText().equals(lesson.code()),id+" reference code");
        click("reference");check(draft.getText().equals("fixture-"+id),id+" lost draft");
        click("walk");sync();
        report.append(id+"\t"+lesson.priority()+"\t"+lesson.steps().size()+"\t"+lesson.recall().size()+"\t"+(int)width+"\tPASS\n");
    }
    private static void interactions(){
        width=1370;height=812;app.setTheme("米色");layout();
        var target=InterviewLesson.find("b01");select(target);
        click("rank-P0");check(list().getItems().size()==3,"P0 backend");
        var field=(TextField)node("interview-search");field.setText("DCL");
        check(list().getItems().size()==1,"DCL search");
        field.getOnAction().handle(new javafx.event.ActionEvent());
        check(view.lesson().id().equals("b03"),"search selection");
        field.clear();click("rank-全部");
        select(InterviewLesson.find("q14"));layout();
        click("rank-P1");check(list().getItems().size()==5,"P1 query");
        click("rank-全部");click("next");click("done");layout();
        check(app.store.flag("interview-done","q14"),"completion");
        ((Button)node("outline-3")).fire();check(view.position()==3,"step index");
        click("another");check(view.lesson().id().equals("q15"),"next question");
        select(InterviewLesson.find("q14"));check(view.position()==3,"resume item");
        click("review");check(view.exportText().equals("fixture-q14"),"restore draft");click("walk");
        click("play");check(view.playing(),"start");
        app.switchTo(AlgoStudio.ScreenMode.LEARN);
        check(!view.playing()&&node("language").isVisible(),"pause on leave");
        app.switchTo(AlgoStudio.ScreenMode.INTERVIEW);layout();
        check(view.position()==3&&view.lesson().id().equals("q14"),"resume view");
        view.seek(0);sync();
    }
    public static void main(String[] args)throws Exception{
        var report=Path.of(args[0]).toAbsolutePath();Files.createDirectories(report.getParent());
        var home=Files.createTempDirectory(report.getParent(),"interview-fixture-");
        System.setProperty("algostudio.home",home.toString());
        var out=new StringBuilder("id\tpriority\tsteps\tchecks\twidth\tstatus\n");
        Platform.startup(()->{
            Platform.setImplicitExit(false);
            Thread.currentThread().setUncaughtExceptionHandler((t,e)->uncaught.compareAndSet(null,e));
        });
        try{
            ui(InterviewUiAudit::begin);
            int count=0;
            for(var item:InterviewLesson.all()){
                int num=count++;
                ui(()->audit(item,num,out));
                if(count%10==0)System.out.println("Checked "+count+" lessons, "+visited+" frames");
            }
            ui(InterviewUiAudit::interactions);
            check(count==69&&visited==407&&questions==237,"catalog coverage");
            Files.writeString(report,out);
            System.out.println("PASS 69 lessons, "+visited+" steps, "+questions+" recall prompts, all query samples and navigation");
        }finally{
            try{if(app!=null)ui(()->{try{app.stop();}catch(Exception e){throw new RuntimeException(e);}});}
            finally{Platform.exit();}
        }
    }
}
