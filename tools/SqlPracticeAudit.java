package cn.algostudio.desktop;

import javafx.application.Platform;
import javafx.scene.Node;
import javafx.scene.control.*;
import javafx.scene.input.*;
import javafx.scene.layout.Region;
import javafx.stage.Stage;
import org.fxmisc.richtext.CodeArea;
import java.nio.file.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.AtomicReference;

/** End-to-end editor, paired result tables, cancellation and persistence on a throwaway profile. */
public final class SqlPracticeAudit {
    private static AlgoStudio app;
    private static InterviewView view;
    private static Region root;
    private static int width=1366,height=768;
    private static final AtomicReference<Throwable> error=new AtomicReference<>();
    private static int checks;
    private static void check(boolean ok,String point){
        checks++;if(!ok)throw new AssertionError(point);
        if(error.get()!=null)throw new AssertionError("JavaFX event failure",error.get());
    }
    private static void ui(Runnable work)throws Exception{
        var task=new FutureTask<Void>(work,null);
        Platform.runLater(task);task.get(25,TimeUnit.SECONDS);
    }
    private static void layout(){
        root.setMinSize(0,0);root.setPrefSize(width,height);root.resize(width,height);
        root.applyCss();root.layout();root.applyCss();root.layout();
    }
    private static Node get(String id){
        var item=root.lookup("#"+id);check(item!=null,"missing #"+id);return item;
    }
    private static Button button(String id){return (Button)get(id);}
    private static void click(String id){
        var b=(ButtonBase)get(id);
        check(!b.isDisabled()&&b.isVisible(),"unavailable #"+id);
        b.fire();layout();
    }
    private static String text(String id){return ((Labeled)get(id)).getText();}
    private static CodeArea area(){return (CodeArea)get("sql-editor").lookup(".code-area");}
    private static void key(Node target, KeyCode code,boolean control){
        target.fireEvent(new KeyEvent(KeyEvent.KEY_PRESSED,"","",code,false,control,false,false));
    }
    private static void select(int number){
        var list=(ListView<?>)get("interview-list");
        list.getSelectionModel().select(number-1);list.scrollTo(number-1);layout();
        check(view.lesson().number().equals(String.format("%02d",number)),"query selection "+number);
    }
    private static void open(){
        app=new AlgoStudio();app.init();
        var s=new Stage();app.create(s,false);root=(Region)s.getScene().getRoot();layout();
        app.reduced=true;app.setTheme("米色");
        click("nav-interview");view=app.interview;
        if(!view.lesson().sql())click("interview-sql");
        if(view.lesson().track()!=InterviewLesson.Track.QUERY)click("interview-query");
        check(get("interview-write").isVisible(),"write entry");
        click("interview-write");
    }
    private static void grade(String sql,boolean shortcut,boolean demo)throws Exception{
        var done=new CompletableFuture<Void>();
        ui(()->{
            if(sql!=null)area().replaceText(sql);
            var b=button("sql-run");
            b.textProperty().addListener((o,a,v)->{
                if("运行判题".equals(v))Platform.runLater(()->done.complete(null));
            });
            if(shortcut)key(area(),KeyCode.ENTER,true);else click(demo?"sql-try-reference":"sql-run");
            check(b.getText().equals("停止"),"SQL run not started");
        });
        done.get(12,TimeUnit.SECONDS);
        ui(()->{
            layout();check(button("sql-run").getText().equals("运行判题"),"run not restored");
            check(!button("sql-try-reference").isDisabled(),"reference locked");
            check(get("sql-results").isVisible(),"no result");
        });
    }
    private static void checkDraft(){
        check(area().isEditable(),"read-only");
        check(area().getAccessibleText().contains("SQL"),"accessibility");
        click("sql-run");check(text("sql-status").contains("请先"),"empty query");
        check(button("sql-field-students-student_id").getText().equals("student_id")
                &&!button("sql-field-students-student_id").isMnemonicParsing(),"underscore");
        area().replaceText("SELECT ");
        click("sql-field-students-student_id");
        area().appendText(" FROM ");click("sql-insert-students");
        check(view.exportText().equals("SELECT student_id FROM students"),"schema insertion: "+view.exportText());
        key(area(),KeyCode.F8,true);
        check(((cn.algostudio.debugger.JavaEditor)get("sql-editor")).breakpoints().isEmpty(),"SQL breakpoint");
        int step=view.position();
        key(area(),KeyCode.RIGHT,false);
        check(view.position()==step&&get("sql-editor").isVisible(),"caret started walkthrough");
        click("sql-input-b");click("sql-additions");
        var p=(TitledPane)get("sql-inputs").lookupAll(".titled-pane").stream().filter(t->t instanceof TitledPane x&&x.getText().equals("查看数据")).findFirst().orElseThrow();
        p.setExpanded(true);layout();
        var table=(TableView<?>)p.lookup(".interview-grid");
        check(table!=null&&(table.getItems().size()==9||table.getItems().size()==21),"new rows");
        click("sql-input-a");check(!get("sql-additions").isManaged(),"extra rows on A");
        click("interview-notes");click("interview-review");
        check(view.exportText().equals("SELECT student_id FROM students"),"shared self-test");
        click("interview-reference");check(view.exportText().equals(view.lesson().code()),"reference");
        click("interview-write");check(view.exportText().equals("SELECT student_id FROM students"),"draft lost");
    }
    private static void cases()throws Exception{
        ui(SqlPracticeAudit::checkDraft);
        grade(null,false,true);
        ui(()->{
            check(text("sql-source-tag").equals("参考试跑")&&text("sql-status").contains("2 / 2"),"demo result");
            check(!app.store.flag("interview-sql-pass","q01"),"reference earned credit");
            check(view.exportText().equals("SELECT student_id FROM students"),"reference overwrote draft");
        });
        var answer=InterviewLesson.find("q01").code();
        grade(answer.replace("IS NOT NULL","IS NOT NULL AND s.student_id <> 8"),true,false);
        ui(()->{
            check(text("sql-status").contains("1 / 2"),"partial status");
            check(text("sql-result-a").endsWith("A  通过")&&text("sql-result-b").endsWith("未通过"),"dual labels");
            check(get("sql-additions").isVisible(),"auto B toggle");
            check(text("sql-detail").contains("少 1 行"),"row count");
            String first=text("sql-detail");click("sql-diff-next");check(!first.equals(text("sql-detail")),"next diff");
            click("sql-diff-prev");check(first.equals(text("sql-detail")),"previous diff");
            click("sql-result-a");check(!get("sql-additions").isVisible(),"switch A");
            click("sql-result-b");click("sql-enlarge");check(root.lookup("#sql-editor")==null,"expand");
            click("sql-toggle-result");check(root.lookup("#sql-results")==null,"collapse");
            click("sql-toggle-result");
            area().replaceText("SELECT bad");
            check(text("sql-source-tag").equals("上次结果"),"changed draft");
            check(!app.store.flag("interview-sql-pass","q01"),"bad SQL credited");
        });
        grade("SELECT student_idd FROM scores",false,false);
        ui(()->{
            check(text("sql-detail").contains("找不到字段"),"hint");
            check(!text("sql-detail").contains("Traceback"),"raw interpreter message");
            click("sql-collapse");
            area().replaceText(answer);click("sql-run");click("sql-run");
            check(text("sql-status").equals("已停止运行"),"stop");
            click("sql-run");select(14);
            check(view.exportText().isBlank(),"new question draft");
            check(root.lookup("#sql-results")==null,"old result");
        });
        String left=InterviewLesson.find("q14").code();
        grade(left.replaceAll("COUNT\\(\\w+\\.emp_id\\)","COUNT(*)"),false,false);
        ui(()->{
            check(text("sql-detail").contains("headcount"),"LEFT JOIN issue");
            check(!app.store.flag("interview-sql-pass","q01"),"cancelled job graded");
            click("sql-differences");
            var table=(TableView<?>)get("sql-diff-table");
            check(table.getItems().equals(List.of(3)),"row index after filtering: "+table.getItems());
            check(table.lookup(".sql-wrong")!=null&&table.lookup(".sql-target")!=null,"coloured diff");
            var top=table.getColumns();check(top.get(1).getText().contains("实际结果")&&top.get(2).getText().contains("预期结果"),"table headers");
            click("interview-review");((TextArea)get("interview-draft")).setText(left);
        });
        var entered=new CompletableFuture<Void>();
        ui(()->{
            key(get("interview-draft"),KeyCode.ENTER,true);
            var run=button("sql-run");
            check(run.getText().equals("停止"),"Ctrl+Enter from self-test");
            run.textProperty().addListener((o,a,b)->{
                if("运行判题".equals(b))Platform.runLater(()->entered.complete(null));
            });
        });
        entered.get(12,TimeUnit.SECONDS);
        ui(()->{
            layout();
            check(text("sql-status").contains("2 / 2")&&view.exportText().equals(left),"self-test grade");
            check(app.store.flag("interview-sql-pass","q14"),"self-test credit");
            click("sql-collapse");click("interview-review");
        });
    }
    private static void all(StringBuilder log)throws Exception{
        ui(()->{
            click("interview-write");
            check(view.exportText().equals(view.lesson().code()),"review to editor");
        });
        for(int n=1;n<=26;n++){
            int current=n;
            var question=InterviewLesson.find(String.format("q%02d",n));
            ui(()->{
                int profile=current%3;
                width=new int[]{1366,1060,850}[profile];height=new int[]{790,650,465}[profile];
                app.setTheme(List.of("黑色","白色","米色").get(profile));
                select(current);layout();
                check(get("sql-editor").getLayoutBounds().getWidth()>=235,question.id()+" editor");
                check(get("sql-run").localToScene(get("sql-run").getBoundsInLocal()).getMaxX()<=width+.5,question.id()+" run clipped");
                check(app.store.flag("interview-sql-pass",question.id())==(current==14),"premature pass");
            });
            grade(question.code(),n%2==0,false);
            ui(()->{
                String id=question.id();
                check(app.store.flag("interview-sql-pass",id)&&!app.store.flag("interview-done",id),id+" separate credit");
                check(text("sql-status").contains("全部通过"),id+" result "+text("sql-status"));
                for(int k=0;k<2;k++){
                    click(k==0?"sql-result-a":"sql-result-b");
                    var table=(TableView<?>)get("sql-diff-table");
                    var expected=question.steps().getLast().grid(k);
                    check(table.getItems().size()==expected.rows().size(),id+" row count");
                    check(table.getColumns().size()==3&&table.getColumns().get(1).getColumns().size()==expected.columns().size(),id+" actual column count");
                    check(table.getColumns().get(2).getColumns().size()==expected.columns().size(),id+" expected column count");
                    check(table.getHeight()>84&&table.getWidth()>500,id+" table layout "+table.getHeight()+" x "+table.getWidth());
                    check(table.lookupAll(".sql-wrong").isEmpty(),id+" marked cell");
                }
                click("sql-collapse");
                check(area().getText().equals(question.code()),id+" retained");
                log.append(id+"\t"+width+"\t"+height+"\t"+(current%2==0?"key":"button")+"\tPASS\tPASS\n");
            });
            if(n%5==0)System.out.println("SQL UI checked "+n);
        }
    }
    private static void lifecycle()throws Exception{
        ui(()->{
            width=1320;height=790;layout();
            select(1);
            check(area().getText().equals(view.lesson().code()),"draft q01");
            area().replaceText("SELECT '草稿';");
            click("sql-run");app.switchTo(AlgoStudio.ScreenMode.LEARN);layout();
            check(get("language").isVisible(),"course language restored");
            app.switchTo(AlgoStudio.ScreenMode.INTERVIEW);layout();
            check(text("sql-status").contains("已停止"),"leave cancels");
            click("interview-transaction");check(!get("interview-write").isManaged(),"transaction");
            click("interview-oral");check(!get("interview-write").isManaged(),"oral");
            click("interview-backend");check(!get("interview-write").isManaged(),"backend");
            click("interview-sql");click("interview-query");select(1);click("interview-write");
            check(view.exportText().equals("SELECT '草稿';"),"draft before close");
            close();
        });
        ui(()->{
            open();check(view.lesson().id().equals("q01"),"restore question");
            check(view.exportText().equals("SELECT '草稿';"),"restart draft");
            check(app.store.entries("interview-sql-pass").size()==26,"persisted passes");
            click("interview-walk");click("interview-next");
            check(view.editor.highlightedLine()==view.lesson().steps().get(1).line(),"walk step after SQL");
        });
    }
    private static void close(){
        try{if(app!=null)app.stop();app=null;}catch(Exception ex){throw new RuntimeException(ex);}
    }
    public static void main(String[] args)throws Exception{
        var file=Path.of(args[0]).toAbsolutePath();Files.createDirectories(file.getParent());
        System.setProperty("algostudio.home",Files.createTempDirectory(file.getParent(),"sql-ui-").toString());
        Platform.startup(()->{
            Platform.setImplicitExit(false);
            Thread.currentThread().setUncaughtExceptionHandler((t,e)->error.compareAndSet(null,e));
        });
        try{
            var log=new StringBuilder("id\twidth\theight\tsubmit\tsample_a\tsample_b\n");
            ui(SqlPracticeAudit::open);cases();all(log);lifecycle();
            check(error.get()==null,"async errors");
            Files.writeString(file,log);
            System.out.println("PASS 26 queries x 2 in UI, reference, focused diff, filters, edits, stop, app restart. Checks "+checks);
        }finally{
            try{ui(SqlPracticeAudit::close);}finally{Platform.exit();}
        }
    }
}
