package cn.algostudio.desktop;

import cn.algostudio.debugger.JavaEditor;
import cn.algostudio.storage.Store;
import javafx.animation.*;
import javafx.application.Platform;
import javafx.css.PseudoClass;
import javafx.geometry.Pos;
import javafx.scene.*;
import javafx.scene.control.*;
import javafx.scene.input.*;
import javafx.scene.layout.*;
import javafx.util.Duration;
import java.util.*;
import static cn.algostudio.desktop.Fx.*;
import static cn.algostudio.desktop.InterviewLesson.Track;

/** Guided explanations have a separate clock, index and saved position from executable algorithms. */
final class InterviewView extends BorderPane {
    private enum Page { WALK, NOTES, REVIEW, SQL }
    private static final PseudoClass ON=PseudoClass.getPseudoClass("chosen");
    private static final List<String> RATES=List.of("0.5×","0.75×","1×","1.5×","2×","4×");
    private final AlgoStudio app;
    private final Store store;
    private final InterviewIndex index;
    private final BorderPane workspace=new BorderPane(), material=new BorderPane(), source=new BorderPane();
    private final SplitPane columns=id(new SplitPane(material,source),"interview-columns");
    final JavaEditor editor=id(new JavaEditor(),"interview-code");
    private final Label name=id(label("","interview-title"),"interview-title"), prompt=para("","interview-prompt");
    private final Label priority=label("","interview-grade"),language=label("","bold","small");
    private final Label stepText=id(label("","mono","small"),"interview-position");
    private final Button done=id(btn("标为已学",this::toggleDone,"small"),"interview-done");
    private final Button play=id(btn("播放",this::togglePlay,"small","interview-play"),"interview-play");
    private final Button prev=id(icon("prev","上一步  ←",()->move(-1)),"interview-prev");
    private final Button next=id(icon("next","下一步  →  /  F8",()->move(1)),"interview-next");
    private final Segment walk=new Segment("分步讲解","interview-walk",()->page(Page.WALK));
    private final Segment notes=new Segment("题目与样例","interview-notes",()->page(Page.NOTES));
    private final Segment review=new Segment("自测","interview-review",()->page(Page.REVIEW));
    private final Segment write=new Segment("手写 SQL","interview-write",()->page(Page.SQL));
    private final HBox sourceTools,transport;
    private SqlPractice practice;
    private final CheckBox wrap=new CheckBox("换行");
    private final Button reference=id(btn("看参考",this::toggleReference,"small"),"interview-reference");
    private final Button locate=icon("search","在参考代码中查找",()->{pause();editor.find();});
    private final Slider slider=id(new Slider(0,1,0),"interview-slider");
    private final ComboBox<String> rate;
    private final TextArea draft=id(new TextArea(),"interview-draft");
    private final InterviewDiagram.Outline outline=new InterviewDiagram.Outline(this::seek);
    private final Button copyCode=id(btn("复制代码",()->copy(exportText()),"small"),"interview-copy");
    private InterviewLesson.Picture lastPicture;
    private final PauseTransition clock=new PauseTransition();
    private final FadeTransition fade=new FadeTransition(Duration.millis(125));
    private final ScrollPane article=id(scroll(new VBox()),"interview-article");
    private InterviewLesson lesson;
    private Page page=Page.WALK;
    private int position,sample;
    private boolean changing,playing,showReference;
    private static final class Segment extends Button {
        Segment(String text,String id,Runnable click){
            super(text);setId(id);setFocusTraversable(false);getStyleClass().add("interview-tab");
            setOnAction(e->click.run());setMinWidth(USE_PREF_SIZE);
        }
        void choose(boolean selected){pseudoClassStateChanged(ON,selected);}
    }
    InterviewView(AlgoStudio app){
        this.app=app;store=app.store;
        style(this,"interview");setId("interview-workspace");
        index=new InterviewIndex(store,this::open);
        setLeft(index);setCenter(workspace);
        workspace.setMinWidth(0);
        material.setMinWidth(266);source.setMinWidth(270);
        columns.setDividerPositions(app.position("interview",.49));
        columns.getDividers().getFirst().positionProperty().addListener((o,a,b)->{
            if(columns.getWidth()>630)app.savePosition("interview",b.doubleValue());
        });
        name.setMaxWidth(Double.MAX_VALUE);HBox.setHgrow(name,Priority.ALWAYS);
        priority.setMinWidth(USE_PREF_SIZE);
        var another=id(btn("下一题",index::next,"small","flat"),"interview-another");
        var head=style(new VBox(7,row(9,priority,name,done,another),prompt),"interview-heading");
        workspace.setTop(head);
        material.setTop(style(row(2,walk,notes,review,write),"interview-tools","interview-tabs"));
        hint(write,"自己写 SQL，按 Ctrl+Enter 自动核对两组样例");
        material.widthProperty().addListener((o,a,b)->fitTabs());
        material.setCenter(article);
        article.setFocusTraversable(false);
        workspace.setCenter(columns);
        editor.setMinSize(0,0);
        wrap.setSelected(!store.flag("interview","noWrap"));editor.setWrapText(wrap.isSelected());
        wrap.setOnAction(e->{store.put("interview","noWrap",!wrap.isSelected());editor.setWrapText(wrap.isSelected());});
        show(reference,false);
        sourceTools=style(row(6,language,spacer(),reference,wrap,locate,copyCode),"interview-tools");
        source.setTop(sourceTools);
        source.setCenter(editor);
        source.heightProperty().addListener((o,a,b)->arrangeOutline());
        draft.setWrapText(true);
        draft.setPromptText("先写出解法或回答，再对照参考。\n草稿按题保存在本机。");
        draft.textProperty().addListener((o,b,value)->{
            if(!changing&&lesson!=null)store.put("interview-draft",lesson.id(),value);
        });
        var speed=store.get("interview","rate","1×");
        rate=id(combo(RATES,RATES.contains(speed)?speed:"1×",r->{
            store.put("interview","rate",r);if(playing)schedule();
        }),"interview-rate");
        rate.setPrefWidth(82);rate.setMinWidth(76);hint(rate,"每个步骤默认停留约 5 秒，可随时调整");
        slider.setMinWidth(35);slider.setBlockIncrement(1);slider.setMaxWidth(Double.MAX_VALUE);
        HBox.setHgrow(slider,Priority.ALWAYS);
        slider.valueProperty().addListener((o,a,b)->{
            if(!changing&&(int)Math.round(b.doubleValue())!=position)seek((int)Math.round(b.doubleValue()));
        });
        slider.setOnMousePressed(e->pause());
        slider.setOnMouseReleased(e->setSlider());
        stepText.setMinWidth(USE_PREF_SIZE);
        var first=id(icon("first","回到第一步",()->seek(0)),"interview-first");
        hint(play,"播放或暂停  空格");
        transport=style(row(8,first,prev,play,next,stepText,slider,rate),"interview-transport");
        workspace.setBottom(transport);
        clock.setOnFinished(e->{
            if(!playing)return;
            showStep(position+1);
            if(position+1>=lesson.steps().size())pause();else schedule();
        });
        theme();index.start();
    }
    InterviewLesson lesson(){return lesson;}
    void jump(String id){index.jump(Objects.requireNonNull(InterviewLesson.find(id)));}
    int position(){return position;}
    boolean playing(){return playing;}
    void resetLayout(){setLeft(index);columns.setDividerPositions(.49);}
    void toggleSidebar(){setLeft(getLeft()==null?index:null);}
    void find(){
        pause();
        if(page==Page.SQL){practice.find();return;}
        if(editor.isVisible()&&editor.getScene()!=null&&editor.getScene().getFocusOwner()!=null){
            for(Node n=getScene().getFocusOwner();n!=null;n=n.getParent())if(n==editor){editor.find();return;}
        }
        setLeft(index);index.focusSearch();
    }
    void theme(){
        if(practice!=null)practice.theme();
        editor.setLight(app.light);editor.setFontSize(app.fontSize);editor.setReduced(app.reduced);
        draft.setStyle("-fx-font-size: "+app.fontSize+"px;");
        if(app.reduced){fade.stop();article.setOpacity(1);}
    }
    private void fitTabs(){
        boolean narrow=write.isManaged()&&material.getWidth()<340;
        walk.setText(narrow?"讲解":"分步讲解");
        notes.setText(narrow?"样例":"题目与样例");
    }
    private void open(InterviewLesson item){
        if(lesson==item)return;
        boolean keepWriting=page==Page.SQL&&item.track()==Track.QUERY;
        pause();detachPractice();changing=true;lesson=item;lastPicture=null;
        sample=0;page=keepWriting?Page.SQL:Page.WALK;showReference=false;
        show(write,item.track()==Track.QUERY);fitTabs();
        position=(int)Math.clamp(store.number("interview-step",item.id(),0),0,item.steps().size()-1);
        name.setText(item.number()+"   "+item.title());hint(name,item.track().name+" · "+item.topic()+" · "+item.frequency());
        prompt.setText(item.prompt());
        priority.setText(item.priority());
        priority.getStyleClass().removeAll("p0","p1","p2");
        priority.getStyleClass().add(item.priority().toLowerCase(Locale.ROOT));
        hint(priority,"沿用手册面经分级 · "+item.frequency()+"，不代表面试概率");
        draft.setText(store.get("interview-draft",item.id()));
        editor.showLesson(item.code(),item.sql(),line->seek(lesson.stepForLine(line,position)));
        slider.setMax(item.steps().size()-1);
        changing=false;
        updateDone();refreshPanels();showStep(position);reveal();
    }
    void reveal(){
        Platform.runLater(()->{
            if(getScene()!=null&&lesson!=null&&source.getCenter()==editor)
                editor.highlight(lesson.steps().get(position).line(),600);
        });
    }
    private void toggleDone(){
        store.put("interview-done",lesson.id(),!store.flag("interview-done",lesson.id()));
        updateDone();index.refreshProgress();
    }
    private void updateDone(){
        boolean completed=store.flag("interview-done",lesson.id());
        done.setText(completed?"✓ 已学":"标为已学");
        done.pseudoClassStateChanged(ON,completed);
        hint(done,completed?"点击取消已学":"标为已学，保留步骤和草稿");
    }
    private void copy(String text){
        var c=new ClipboardContent();c.putString(text);
        app.toast(Clipboard.getSystemClipboard().setContent(c)?"已复制到剪贴板":"无法访问剪贴板");
    }
    String exportText(){
        if(page==Page.SQL)return practice.editor.getCode();
        return source.getCenter()==draft?draft.getText():lesson.code();
    }
    void suspend(){
        pause();if(practice!=null)practice.cancel();
    }
    void runSql(){
        if(lesson.track()!=Track.QUERY)return;
        if(page!=Page.SQL){
            boolean fromDraft=page==Page.REVIEW&&!showReference&&!draft.getText().isBlank();
            page(Page.SQL);
            if(!fromDraft)return;
        }
        practice.submit(false);
    }
    private void toggleReference(){
        showReference=!showReference;refreshPanels();reveal();
    }
    private void detachPractice(){
        if(practice==null||!practice.mounted())return;
        sample=practice.sample();
        practice.unmount();
        material.setCenter(article);source.setTop(sourceTools);
        workspace.setCenter(columns);workspace.setBottom(transport);
        changing=true;
        try{draft.setText(store.get("interview-draft",lesson.id()));}
        finally{changing=false;}
    }
    private void refreshPanels(){
        walk.choose(page==Page.WALK);notes.choose(page==Page.NOTES);review.choose(page==Page.REVIEW);
        write.choose(page==Page.SQL);
        if(page==Page.SQL){
            if(practice==null)practice=new SqlPractice(app,this::copy,index::refreshProgress);
            if(!practice.mounted()){
                workspace.setCenter(null);
                source.setBottom(null);source.setTop(practice.tools);source.setCenter(practice.editor);
                material.setCenter(practice.guide);
                practice.mount(columns,lesson,sample);
                workspace.setCenter(practice.split);workspace.setBottom(practice.actions);
            }
            return;
        }
        detachPractice();
        boolean writing=page==Page.REVIEW&&!showReference;
        show(reference,page==Page.REVIEW);
        show(locate,!writing&&page!=Page.REVIEW);show(wrap,!writing&&page!=Page.REVIEW);
        reference.setText(showReference?"回草稿":"看参考");
        source.setCenter(writing?draft:editor);
        copyCode.setText(writing?"复制草稿":"复制代码");
        language.setText(writing?"本题草稿":lesson.language());
        hint(language,writing?"只在本机保存，不执行草稿":lesson.fileName()+" · 点击行号定位讲解，可拖选复制");
        arrangeOutline();
    }
    private void arrangeOutline(){
        boolean visible=lesson!=null&&lesson.sql()&&page==Page.WALK&&source.getHeight()>=445;
        if(visible!=(source.getBottom()!=null))source.setBottom(visible?outline:null);
    }
    private void page(Page target){
        pause();
        if(target==Page.SQL&&lesson.track()!=Track.QUERY)return;
        page=target;showReference=false;refreshPanels();
        if(page==Page.SQL)return;
        if(page==Page.WALK)showStep(position);
        else renderArticle();
        reveal();
    }
    private void setSlider(){
        changing=true;slider.setValue(position);changing=false;
    }
    void seek(int index){
        pause();
        if(page!=Page.WALK){page=Page.WALK;showReference=false;refreshPanels();}
        showStep(index);
    }
    private void move(int delta){seek(position+delta);}
    private void showStep(int index){
        position=Math.clamp(index,0,lesson.steps().size()-1);
        store.put("interview-step",lesson.id(),position);
        prev.setDisable(position==0);
        next.setDisable(position+1==lesson.steps().size());
        stepText.setText((position+1)+" / "+lesson.steps().size());
        slider.setAccessibleText("第 "+(position+1)+" 步，共 "+lesson.steps().size()+" 步");
        if(!slider.isValueChanging())setSlider();
        var step=lesson.steps().get(position);
        editor.highlight(step.line(),playing?interval():670);
        if(page!=Page.SQL)renderArticle();
        updatePlay();
    }
    private double interval(){
        return 5000/Double.parseDouble(rate.getValue().replace("×",""));
    }
    private void schedule(){clock.setDuration(Duration.millis(interval()));clock.playFromStart();}
    private void updatePlay(){
        play.setText(playing?"暂停":position+1==lesson.steps().size()?"重播":"播放");
        play.setGraphic(glyph(playing?"pause":"play"));
    }
    void pause(){
        clock.stop();
        if(playing){playing=false;updatePlay();}
    }
    private void togglePlay(){
        if(playing){pause();return;}
        if(page!=Page.WALK)page(Page.WALK);
        if(position+1==lesson.steps().size())showStep(0);
        playing=true;updatePlay();schedule();
    }
    void keys(KeyEvent e){
        if(page==Page.SQL)return;
        if(e.isAltDown()||e.isControlDown()||e.isMetaDown())return;
        for(Node n=getScene().getFocusOwner();n!=null;n=n.getParent()){
            if(n instanceof TextInputControl||n instanceof ComboBoxBase<?>||n instanceof TitledPane
                    ||n instanceof TableView<?>||n instanceof Slider||n instanceof CheckBox)return;
        }
        switch(e.getCode()){
            case LEFT -> move(-1);
            case RIGHT,F7,F8 -> move(1);
            case SPACE -> togglePlay();
            case HOME -> seek(0);
            case END -> seek(lesson.steps().size()-1);
            default -> {return;}
        }
        e.consume();
    }

    private void renderArticle(){
        var flow=style(new VBox(12),"interview-reading");
        flow.setMinWidth(0);
        if(page==Page.WALK)walkthrough(flow);
        else if(page==Page.NOTES)notes(flow);
        else review(flow);
        fade.stop();
        article.setContent(flow);article.setVvalue(0);
        if(app.reduced||getScene()==null||page!=Page.WALK){article.setOpacity(1);return;}
        fade.setNode(article);fade.setFromValue(.82);fade.setToValue(1);fade.playFromStart();
    }
    private void walkthrough(VBox flow){
        var step=lesson.steps().get(position);
        if(lesson.sql())outline.update(lesson,position,sample);
        var pick=id(new MenuButton("第 "+(position+1)+" 步"),"interview-jump");
        pick.getStyleClass().add("interview-jump");
        for(int i=0;i<lesson.steps().size();i++){
            int dest=i;
            var action=item((i+1)+"  "+lesson.steps().get(i).title(),()->seek(dest));
            pick.getItems().add(action);
        }
        pick.setOnShowing(e->pause());
        hint(pick,"跳转到任意讲解步骤");
        var location=label("第 "+step.line()+" 行","small","dim");
        var crumb=row(6,pick,location,spacer());
        if(!lesson.sources().isEmpty())crumb.getChildren().add(sampleChoice());
        var headline=id(para(step.title(),"interview-step-title"),"interview-step-title");
        var text=id(para(step.text(),"interview-body"),"interview-explanation");
        flow.getChildren().addAll(crumb,headline,text);
        if(step.picture()!=null){
            flow.getChildren().add(InterviewDiagram.picture(step.picture(),lastPicture,article.getViewportBounds().getWidth()-32,app.reduced));
        }
        lastPicture=step.picture();
        if(!step.state().isBlank()){
            var state=id(para(step.state(),"interview-state"),"interview-state");
            flow.getChildren().add(state);
        }
        var grid=step.grid(sample);
        if(grid!=null){
            flow.getChildren().add(InterviewTables.view(grid,!lesson.sql(),this::copy));
            if(lesson.sql()){
                var detail=step.grids().get(sample);
                if(position>0){
                    int before=lesson.steps().get(position-1).grid(sample).rows().size();
                    flow.getChildren().add(para("上一步 "+before+" 行   →   当前 "+detail.rows().size()+" 行","small","muted"));
                }
            }
        }else if(!lesson.sql()&&position==0){
            flow.getChildren().add(block("整体思路",lesson.idea()));
        }else if(lesson.track()==Track.TRANSACTION&&position==0){
            flow.getChildren().add(block("示例条件",lesson.notes().getFirst().body()));
        }
        if(position+1==lesson.steps().size()){
            if(!lesson.output().isBlank())flow.getChildren().add(block("完整程序输出",lesson.output()));
            if(lesson.track()==Track.ORAL)flow.getChildren().add(block("面试时可以这样回答",lesson.idea()));
            if(lesson.track()==Track.TRANSACTION||lesson.track()==Track.QUERY){
                lesson.notes().stream().filter(n->n.title().equals("易错点")).findFirst()
                        .ifPresent(n->flow.getChildren().add(block(n.title(),n.body())));
            }
            if(lesson.track()==Track.QUERY)flow.getChildren().add(btn("自己写 SQL 并判题",()->page(Page.SQL),"small","interview-cta"));
            else flow.getChildren().add(btn("试着自己回答",()->page(Page.REVIEW),"small","interview-cta"));
            links(flow);
        }
    }
    private HBox sampleChoice(){
        var box=row(3,label("样例","small","muted"));
        for(int i=0;i<2;i++){
            int key=i;
            var button=id(btn(i==0?"A":"B",()->{
                if(key==sample)return;
                pause();sample=key;renderArticle();
            },"small","interview-case"),i==0?"interview-sample-a":"interview-sample");
            button.pseudoClassStateChanged(ON,i==sample);
            String tip=i==0?"手册样例 A":"扩展样例 B";
            hint(button,tip+"，切换数据并保留讲解位置");
            button.setAccessibleText(tip+(sample==i?"，已选中":""));
            box.getChildren().add(button);
        }
        return box;
    }
    private void notes(VBox flow){
        var course=lesson;
        flow.getChildren().addAll(para(course.track().name+"  ·  "+course.frequency(),"green","small","bold"),
                para(course.idea(),"interview-body"));
        if(!course.sources().isEmpty()){
            flow.getChildren().add(row(6,label("输入数据","bold"),spacer(),sampleChoice()));
            flow.getChildren().add(para("A 为手册样例，B 为扩展样例。中间表按解题思路展示，实际执行顺序由数据库决定。","small","muted"));
            for(var source:course.sources()){
                var data=source.get(sample);
                var section=new TitledPane(data.name()+"   ·   "+data.rows().size()+" 行",InterviewTables.view(data,false,this::copy));
                section.setAnimated(false);section.setExpanded(false);section.setMinWidth(0);
                flow.getChildren().add(section);
            }
            var result=course.steps().getLast().grid(sample);
            var show=new TitledPane("预期结果   ·   "+result.rows().size()+" 行",InterviewTables.view(result,false,this::copy));
            show.setExpanded(false);show.setAnimated(false);flow.getChildren().add(show);
        }
        for(var note:course.notes()){
            if(sample==1&&note.title().equals("手册样例解读"))continue;
            flow.getChildren().add(block(note.title(),note.body()));
        }
        if(!course.output().isBlank())flow.getChildren().add(block("完整程序输出",course.output()));
        links(flow);
    }
    private VBox block(String title,String body){
        return style(new VBox(5,para(title,"bold","small","green"),para(body,"interview-body")),"interview-block");
    }
    private void review(VBox flow){
        flow.getChildren().addAll(para("先答，再核对","interview-step-title"),
                para("在右侧写出思路或代码，再点“查看答案”核对。每题的草稿会单独保存。","small","muted"));
        if(lesson.track()==Track.QUERY){
            flow.getChildren().add(para("这里与「手写 SQL」共用本题草稿。写好查询后按 Ctrl+Enter 运行两组样例。","small","green"));
            flow.getChildren().add(btn("打开手写 SQL",()->page(Page.SQL),"small","interview-cta"));
        }
        int i=0;
        for(var note:lesson.recall()){
            var reveal=btn("查看答案",()->{},"small","flat");
            var answer=para(note.body(),"interview-state");
            show(answer,false);
            reveal.setOnAction(e->{
                boolean open=!answer.isVisible();
                show(answer,open);reveal.setText(open?"收起答案":"查看答案");
            });
            var question=para((++i)+".  "+note.title(),"interview-body","bold");
            var card=style(new VBox(6,question,reveal,answer),"interview-block");
            card.setMinWidth(0);
            flow.getChildren().add(card);
        }
        links(flow);
    }
    private void links(VBox flow){
        if(lesson.related().isEmpty())return;
        flow.getChildren().add(label("关联练习","bold","small","dim"));
        for(String key:lesson.related()){
            var item=InterviewLesson.find(key);
            var link=btn(item.track().tab+" "+item.number()+"  ·  "+item.title(),()->index.jump(item),"small","interview-related");
            link.setAlignment(Pos.CENTER_LEFT);link.setWrapText(true);link.setMinWidth(0);link.setMaxWidth(Double.MAX_VALUE);
            link.setMinHeight(USE_PREF_SIZE);
            flow.getChildren().add(link);
        }
    }
}
