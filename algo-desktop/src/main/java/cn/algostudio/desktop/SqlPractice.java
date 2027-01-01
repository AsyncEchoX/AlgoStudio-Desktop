package cn.algostudio.desktop;

import cn.algostudio.debugger.JavaEditor;
import java.util.*;
import java.util.concurrent.CancellationException;
import java.util.function.Consumer;
import javafx.application.Platform;
import javafx.css.PseudoClass;
import javafx.geometry.*;
import javafx.scene.control.*;
import javafx.scene.layout.*;
import static cn.algostudio.desktop.Fx.*;

/** The exercise borrows the walkthrough's two columns. Its lower split is created only after a run. */
final class SqlPractice {
    private static final PseudoClass ON=PseudoClass.getPseudoClass("chosen");
    final JavaEditor editor=id(new JavaEditor(),"sql-editor");
    final ScrollPane guide=id(scroll(new VBox()),"sql-inputs");
    final HBox tools,actions;
    final SplitPane split=id(new SplitPane(),"sql-vertical");
    private final AlgoStudio app;
    private final Consumer<String> copy;
    private final Runnable passed;
    private final SqlResults output;
    private final Button run=id(btn("运行判题",()->submit(false),"sql-run"),"sql-run");
    private final Button reference=id(btn("试跑参考",()->submit(true),"small","flat"),"sql-try-reference");
    private final Button toggle=id(btn("查看结果",this::toggleResult,"small","flat"),"sql-toggle-result");
    private final Label status=id(label("","small","bold"),"sql-status");
    private final Label counts=label("","small","muted");
    private final Label draftNote=label("","dim");
    private final Button[] cases=new Button[2];
    private final CheckBox additional=id(new CheckBox("只看新增"),"sql-additions");
    private final CheckBox wrap=id(new CheckBox("换行"),"sql-wrap");
    private final VBox tables=new VBox(9);
    private final Label intro=para("","small","dim");
    private final Label prompt=id(para("","prose"),"sql-question");
    private SplitPane columns;
    private SqlExercise lesson;
    private SqlJudge.Run active;
    private SqlJudge.Verdict last;
    private String submitted="";
    private boolean loading,demo,full;
    private int sample;
    private double ratio=.50;

    SqlPractice(AlgoStudio app,Consumer<String> copy,Runnable passed){
        this.app=app;this.copy=copy;this.passed=passed;
        output=new SqlResults(this::select,copy,this::enlarge,this::collapse);
        split.setOrientation(Orientation.VERTICAL);split.setMinSize(0,0);
        split.heightProperty().addListener((o,a,b)->{
            if(b.doubleValue()>0&&b.doubleValue()<306&&split.getItems().size()==2)
                Platform.runLater(()->{if(columns!=null&&split.getHeight()<306&&split.getItems().size()==2)expandOnly();});
        });
        wrap.setSelected(!app.store.flag("interview","sql-nowrap"));editor.setWrapText(wrap.isSelected());
        wrap.setOnAction(e->{editor.setWrapText(wrap.isSelected());app.store.put("interview","sql-nowrap",!wrap.isSelected());});
        var copySql=id(btn("复制 SQL",()->copy.accept(editor.getCode()),"small"),"sql-copy-code");
        var lang=label("SQL","bold","green");
        hint(lang,"SQLite 离线运行。仅可提交一条 SELECT 或 WITH 查询。");
        draftNote.setMaxWidth(Double.MAX_VALUE);HBox.setHgrow(draftNote,Priority.ALWAYS);
        tools=style(row(7,lang,draftNote,wrap,icon("search","查找 SQL",editor::find),copySql),"interview-tools");
        editor.onChange(text->{
            if(loading||lesson==null)return;
            app.store.put("interview-draft",lesson.id(),text);
            if(active!=null)cancel();
            if(last!=null)output.mark(demo,!demo&&!submitted.equals(text));
            updateStatus();
        });
        editor.setMinSize(0,0);
        var picks=row(6,label("输入表","bold"));
        for(int i=0;i<2;i++){
            int key=i;
            cases[i]=id(btn("样例 "+(i==0?"A":"B"),()->select(key),"small","interview-case"),"sql-input-"+(i==0?"a":"b"));
            picks.getChildren().add(cases[i]);
        }
        var opts=row(5,additional,spacer(),counts);
        additional.setOnAction(e->refreshTables());
        hint(additional,"只显示样例 B 相比 A 追加的输入行。判题始终使用两组完整数据。");
        var body=style(new VBox(8,prompt,picks,opts,tables,intro),"sql-guide");
        body.setMinWidth(0);guide.setContent(body);guide.setFocusTraversable(false);
        guide.getStyleClass().add("sql-view");
        run.setGraphic(glyph("play"));hint(run,"运行自己的 SQL，在样例 A 和 B 上判题  Ctrl+Enter");
        hint(reference,"用相同的数据运行内置查询，不覆盖草稿，不记通过。");
        status.setMaxWidth(Double.MAX_VALUE);HBox.setHgrow(status,Priority.ALWAYS);
        var shortcut=label("Ctrl + Enter","dim");
        actions=style(row(8,status,toggle,reference,shortcut,run),"interview-transport","sql-actions");
        actions.widthProperty().addListener((o,a,b)->show(shortcut,b.doubleValue()>730));
        show(toggle,false);theme();
    }
    void theme(){
        editor.setLight(app.light);editor.setFontSize(app.fontSize);editor.setReduced(app.reduced);
    }
    void mount(SplitPane pair,InterviewLesson item,int selected){
        mount(pair,SqlExercise.from(item),selected);
    }
    void mount(SplitPane pair,SqlExercise item,int selected){
        columns=pair;
        if(lesson==null || !lesson.id().equals(item.id())){
            cancel();lesson=item;last=null;demo=false;submitted="";output.clear();
        }
        prompt.setText(lesson.prompt());
        show(prompt,!lesson.prompt().isBlank());
        String text=app.store.get("interview-draft",lesson.id());
        loading=true;
        try{editor.openSqlDraft(text);}
        finally{loading=false;}
        columns.setMinHeight(94);
        split.getItems().setAll(columns);full=false;
        additional.setSelected(false);select(selected);
        if(last!=null)output.mark(demo,!demo&&!submitted.equals(text));
        updateStatus();
        Platform.runLater(()->{if(columns!=null&&editor.getScene()!=null)editor.focusCode();});
    }
    void unmount(){
        cancel();rememberRatio();
        split.getItems().clear();columns=null;
    }
    boolean mounted(){return columns!=null;}
    int sample(){return sample;}
    boolean running(){return active!=null;}
    private void select(int which){
        showInput(which);
        if(last!=null)output.sample(which);
    }
    private void showInput(int which){
        sample=which;
        for(int k=0;k<2;k++)cases[k].pseudoClassStateChanged(ON,k==sample);
        show(additional,sample==1 && lesson.appendOnly());
        refreshTables();guide.setVvalue(0);
    }
    private void refreshTables(){
        tables.getChildren().clear();
        var names=lesson.task().tables();
        boolean extended=sample==1&&lesson.appendOnly();
        boolean additions=extended&&additional.isSelected();
        counts.setText(names.size()+" 张表 · 点击字段插入");
        for(int i=0;i<names.size();i++){
            String name=names.get(i);
            var input=lesson.sources().get(i);
            var data=input.get(sample);
            int old=input.getFirst().rows().size(),added=data.rows().size()-old;
            var shown=additions?new InterviewLesson.Grid(name+" · 新增",data.columns(),data.rows().subList(old,data.rows().size())):data;
            var insert=id(btn(name,()->editor.insertIdentifier(name),"sql-name"),"sql-insert-"+name);
            insert.setMnemonicParsing(false);
            hint(insert,"在光标处插入表名 "+name);
            String change=sample==0||additions?"":extended?"  ·  新增 "+added+" 行":"  ·  独立样例";
            var meta=label(shown.rows().size()+" 行"+change,"small","dim");
            var fields=new FlowPane(5,5);fields.setMinWidth(0);fields.setPrefWrapLength(178);
            var ddl=lesson.inputs().get(name).ddl().lines().map(String::strip).toList();
            for(String field:data.columns()){
                var chip=id(btn(field,()->editor.insertIdentifier(field),"sql-field"),"sql-field-"+name+"-"+field);
                chip.setMnemonicParsing(false);
                String type=ddl.stream().filter(line->line.startsWith(field+" ")).findFirst().orElse(field);
                hint(chip,type.replaceAll(",$","")+"\n点击插入字段名");
                fields.getChildren().add(chip);
            }
            var showRows=section("查看数据",shown);
            var block=style(new VBox(6,row(6,insert,spacer(),meta),fields,showRows),"interview-block","sql-source");
            block.setMinWidth(0);tables.getChildren().add(block);
        }
        var expected=lesson.expected().get(sample);
        tables.getChildren().add(section("预期结果 · "+expected.rows().size()+" 行",expected));
        intro.setText("写一条 SELECT 或 WITH 查询。Ctrl+Enter 同时验证 A、B 两组完整数据。列别名可不同，列顺序和行顺序要与题目一致。数值误差须小于 0.000001。文本和 NULL 分开判断。"+
                "\n\n本机使用 SQLite，部分 MySQL 函数、除法和排序规则可能不同。两组通过仅说明样例符合预期。");
    }
    private TitledPane section(String text,InterviewLesson.Grid data){
        var section=new TitledPane(text,null);
        section.setAnimated(false);section.setExpanded(false);section.setMinWidth(0);
        section.expandedProperty().addListener((o,a,b)->{
            if(b&&section.getContent()==null)section.setContent(InterviewTables.view(data,false,copy));
        });
        return section;
    }

    void submit(boolean trial){
        if(active!=null){cancel();return;}
        if(!mounted())return;
        var sql=trial?lesson.code():editor.getCode();
        if(sql.isBlank()){
            if(full)collapse();
            banner("请先在右侧写入 SQL。","gold");editor.focusCode();return;
        }
        var exercise=lesson;
        var id=exercise.id();
        var job=new SqlJudge.Run();active=job;
        run.setText("停止");run.setGraphic(glyph("stop"));run.getStyleClass().add("stopping");
        hint(run,"停止当前查询");reference.setDisable(true);
        if(full)collapse();
        banner((trial?"试跑参考":"判题中")+"  ·  正在运行两组样例…","blue");
        app.workers.submit(()->{
            try{
                var result=job.execute(exercise.task(),exercise.inputs(),sql);
                Platform.runLater(()->{
                    if(active!=job||!mounted()||!lesson.id().equals(id))return;
                    idle();last=result;demo=trial;submitted=sql;
                    if(!demo&&result.passed()==2){
                        app.store.put("interview-sql-pass",id,true);
                        passed.run();
                    }
                    output.mark(trial,false);output.setVerdict(result);
                    showInput(result.firstFailure());
                    display();updateStatus();
                });
            }catch(CancellationException ignored){
                // Navigation, editing and a second click on the run button retire the previous job.
            }catch(RuntimeException e){
                Platform.runLater(()->{
                    if(active==job){idle();banner("查询引擎无法读取结果，请重试。","red");}
                });
            }
        });
    }
    private void idle(){
        active=null;
        run.setText("运行判题");run.setGraphic(glyph("play"));run.getStyleClass().remove("stopping");
        hint(run,"运行自己的 SQL，在样例 A 和 B 上判题  Ctrl+Enter");reference.setDisable(false);
    }
    void cancel(){
        if(active==null)return;
        var job=active;idle();job.cancel();
        banner("已停止运行","muted");
    }
    private void banner(String text,String color){
        status.setText(text);hint(status,text);
        status.getStyleClass().removeAll("muted","green","red","gold","blue");
        status.getStyleClass().add(color);
    }
    private void updateStatus(){
        if(active!=null)return;
        draftNote.setText(editor.getCode().isBlank()?"在下方写查询":"我的草稿");
        if(last==null){
            if(app.store.flag("interview-sql-pass",lesson.id()))banner("本题曾通过 2 / 2 组样例","green");
            else banner("SQLite  ·  双样例判题  ·  草稿自动保存","muted");
        }else if(!demo&&!submitted.equals(editor.getCode())){
            banner("草稿已修改，显示上次结果","gold");
        }else{
            boolean ok=last.passed()==2;
            String what=demo?"参考试跑  ·  ":ok?"全部通过  ·  ":last.cases().stream().anyMatch(c->!c.error().isEmpty())?"运行出错  ·  ":"未通过  ·  ";
            banner(what+last.passed()+" / 2"+(demo?"  ·  不计进度":""),ok?"green":"red");
        }
        show(toggle,last!=null);
        toggle.setText(full?"返回编辑":split.getItems().contains(output)?"收起结果":"查看结果");
    }
    private void toggleResult(){
        if(last==null)return;
        if(split.getItems().contains(output))collapse();else display();
    }
    private void rememberRatio(){
        if(split.getItems().size()==2)ratio=Math.clamp(split.getDividerPositions()[0],.24,.74);
    }
    private void display(){
        if(last==null)return;
        if(split.getHeight()<352){expandOnly();return;}
        if(split.getItems().size()!=2){
            split.getItems().setAll(columns,output);
            // Initialize the new divider against both panes before restoring its saved ratio.
            split.applyCss();
            split.layout();
        }else rememberRatio();
        full=false;output.enlarged(false);
        split.setDividerPositions(ratio);updateStatus();
    }
    private void expandOnly(){
        rememberRatio();split.getItems().setAll(output);
        full=true;output.enlarged(true);updateStatus();
    }
    private void enlarge(){
        if(!full)expandOnly();else if(split.getHeight()<352)collapse();else display();
    }
    private void collapse(){
        rememberRatio();full=false;
        if(columns!=null)split.getItems().setAll(columns);
        updateStatus();
        if(columns!=null)editor.focusCode();
    }
    void find(){
        if(full)collapse();editor.find();
    }
}
