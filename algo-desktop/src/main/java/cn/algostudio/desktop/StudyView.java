package cn.algostudio.desktop;

import cn.algostudio.core.*;
import cn.algostudio.engine.Player;
import cn.algostudio.library.Catalog;
import cn.algostudio.library.CodeTop;
import cn.algostudio.library.CodeTopFrequency;
import cn.algostudio.library.Tutorial;
import cn.algostudio.library.CppCatalog;
import cn.algostudio.renderer.VisualBoard;
import cn.algostudio.storage.Store;
import javafx.application.Platform;
import javafx.geometry.*;
import javafx.scene.Node;
import javafx.scene.control.*;
import javafx.scene.layout.*;
import java.util.*;
import java.util.concurrent.*;
import static cn.algostudio.desktop.Fx.*;

/** One independent tab. Only immutable traces cross the worker/JavaFX boundary. */
final class StudyView extends BorderPane implements Controls.Target {
    final AlgoStudio app;
    final Store store;
    final Lesson lesson;
    final Language language;
    // Read by the profile upgrade probe compiled against both current and legacy images.
    final boolean cpp;
    /** A language change keeps one scene and one logical step. No old view or worker is retained. */
    record LanguageState(VisualBoard board,String input,int step,double speed,boolean chart,int graph,
                         int page,int inspector,boolean writing,boolean predict,boolean playing,
                         String draft,Boolean verdict,CppCatalog.SourcePosition position,
                         InputDock.Draft inputDraft,int totalSteps,Frame frame,Frame previous) {}
    private record Request(String text,boolean autoplay,boolean append,boolean firstLoad){}
    record Transfer(LanguageState snapshot,Request request){}
    private LanguageState switching;
    private Request activeRun;
    private Boolean quizVerdict;
    final Player player=new Player();
    final VisualBoard canvas;
    final WatchPane watch;
    final InputDock dock;
    final Controls transport;
    final TabPane pages=style(new TabPane(),"topics");
    static final int QUESTION=1, GUIDE=2, PERSONAL=4;
    final Label explanation=para("正在执行算法…","explain");
    final Label action=label("准备","badge"), position=label("","dim","mono");
    final Label result=label("","mono","green","small");
    private final BorderPane animation=new BorderPane();
    private final StackPane stage=new StackPane();
    private final BorderPane left=new BorderPane();
    private final SplitPane panes;
    private final VBox description=new VBox(7);
    private final VBox challenge=new VBox(6);
    private final VBox bottom=new VBox();
    private final ComboBox<String> mode;
    private final Label displayTitle=label("","bold","green");
    private HBox viewTools;
    private Button chartToggle;
    private ComboBox<String> graphToggle;
    private CheckMenuItem layerBreakpoint;
    private int layerLine;
    private boolean allowBars,allowGraph;
    private int toolbarExtra;
    private final Label sample=label("","small","muted","mono");
    private final HBox errorPane;
    private final Label errorText=para("","red","small");
    private final Button stars;
    private final Button cancel;
    private final Reading reading;
    private Future<?> task;
    private int ticket;
    boolean closed;
    private boolean hidden,chart,firstLoad=true;
    private double divider;
    private String invalid;
    boolean loading=true;
    String input,pendingNote;
    Practice practice;

    StudyView(AlgoStudio app,Lesson lesson){this(app,lesson,null);}
    StudyView(AlgoStudio app,Lesson lesson,Transfer transfer){
        this.app=app;this.store=app.store;this.lesson=lesson;
        language=app.language;cpp=language==Language.CPP;
        LanguageState state=transfer==null?null:transfer.snapshot();
        switching=state;
        canvas=state==null?new VisualBoard():state.board();
        chart=state==null?Set.of("container","rain","histogram","ct1149-rain","ct1149-rain-stack").contains(lesson.id()):state.chart();
        canvas.setBars(chart);
        input=state==null?store.get("input",lesson.id(),lesson.examples().getFirst().input()):state.input();
        reading=new Reading(this);
        watch=new WatchPane(this);
        dock=new InputDock(this);
        var speed=state==null?app.savedSpeed():state.speed();
        transport=new Controls(this,speed);player.speed(speed);
        transport.setDisable(true);
        style(left,"panel");left.setMinWidth(298);
        stars=icon("star","收藏或取消收藏",this::star);updateStar();
        var edit=id(action("input","输入数据",this::edit,"soft","small"),"edit-input");
        cancel=action("stop","取消计算",this::cancel,"small");
        mode=style(combo(List.of("演示模式","预测模式","默写模式"),"演示模式",this::mode),"small");
        mode.setPrefWidth(105);mode.setMinWidth(92);
        Button side=icon("side","显示或隐藏代码面板",this::toggleCode);
        HBox.setHgrow(sample,Priority.ALWAYS);sample.setMaxWidth(Double.MAX_VALUE);
        var toolbar=style(row(6,edit,sample,cancel,stars,mode,side),"toolstrip");
        toolbar.widthProperty().addListener((o,a,b)->{
            show(sample,b.doubleValue()>406);
            show(stars,b.doubleValue()>345);
        });
        HBox.setHgrow(errorText,Priority.ALWAYS);
        errorPane=style(row(5,errorText,btn("修改",this::edit,"flat","small"),btn("默认",this::reset,"flat","small")),"row-line");
        show(errorPane,false);
        left.setTop(new VBox(toolbar,errorPane));
        var visualTab=tab("动画",animation);
        var question=tab("题目",null);question.setId("question-tab");
        var guide=tab("思路",null);var lines=tab("逐行讲解",null);var personal=tab("笔记与复习",null);
        pages.getTabs().setAll(visualTab,question,guide,lines,personal);
        pages.getSelectionModel().selectedItemProperty().addListener((o,a,b)->{
            if(b==null)return;
            if(b!=visualTab)pause();
            if(b==question&&question.getContent()==null)question.setContent(scroll(QuestionPane.create(this,false)));
            if(b==guide&&guide.getContent()==null)guide.setContent(reading.guide());
            if(b==lines&&lines.getContent()==null)lines.setContent(reading.lines());
            if(b==personal)personal.setContent(reading.personal());
        });
        left.setCenter(pages);
        viewTools=tools();
        if(state!=null){
            watch.inspector.getSelectionModel().select(state.inspector());
            if(graphToggle!=null)graphToggle.getSelectionModel().select(state.graph());
            previewSource();
            watch.inspect(state.frame(),state.previous());
            dock.restore(state.inputDraft());
            action.setText(state.frame().op().label);
            if(!state.writing()&&state.page()>0)pages.getSelectionModel().select(state.page());
            transport.update(state.step(),state.totalSteps(),false);
        }
        animation.setTop(viewTools);
        style(animation,"canvas");
        stage.getChildren().add(canvas);canvas.setMinSize(0,0);stage.setMinSize(0,60);
        animation.setCenter(stage);
        style(description,"composition");
        result.setMaxWidth(Double.MAX_VALUE);HBox.setHgrow(result,Priority.ALWAYS);
        var topLine=style(row(8,action,position,spacer(),result),"step-title");
        ScrollPane scroll=scroll(explanation);scroll.setMaxHeight(76);scroll.setMinHeight(39);
        scroll.setPrefHeight(49);
        scroll.setFitToHeight(false);
        description.getChildren().addAll(topLine,scroll);
        style(challenge,"quiz");show(challenge,false);
        bottom.getChildren().addAll(description,challenge,dock);
        animation.heightProperty().addListener((o,a,b)->{
            boolean compact=b.doubleValue()<336;
            description.getStyleClass().remove("compact");if(compact)description.getStyleClass().add("compact");
            boolean tiny=b.doubleValue()<270;
            scroll.setPrefHeight(tiny?31:compact?36:49);scroll.setMinHeight(compact?28:39);
            show(dock,!compact||b.doubleValue()>=295);
        });
        animation.setBottom(bottom);
        divider=app.position("code",.575);
        panes=new SplitPane(left,watch);panes.setMinSize(0,0);panes.setDividerPositions(divider);
        setMinSize(0,0);setCenter(panes);setBottom(transport);
        if(store.flag("prefs","hideCode"))toggleCode();
        if(state!=null&&state.writing()){
            // Switching a practice draft must never flash the reference solution.
            setCenter(label("正在载入 "+languageName()+" 的默写草稿…","muted"));setBottom(null);
        }
        applyTheme();
        if(transfer!=null&&transfer.request()!=null){
            Request request=transfer.request();
            firstLoad=request.firstLoad();
            runInput(request.text(),request.autoplay(),request.append());
        }else runInput(input);
    }
    String languageKey(){return lesson.id()+language.suffix();}
    String languageName(){return language.display();}
    String displayReturn(String value){return language==Language.PYTHON&&"void".equals(value)?"None":value;}
    String displayVariable(String key,String value){
        // Only adapt the common trace's return marker. Never rewrite input, output or user strings.
        return key.startsWith("返回 · ")?displayReturn(value):value;
    }
    void previewSource(){
        if(switching==null)return;
        int expected=switching.position().line(language);
        watch.editor.highlight(expected);watch.explain(expected);
        position.setText("L"+expected);
        explanation.setText(lesson.notes().getOrDefault(expected,"正在核验 "+languageName()+" 的运行结果…"));
    }
    Transfer releaseForLanguage(){
        // Hand the live canvas, including manual camera, dragged vertices and folded branches,
        // to the successor. A second switch can arrive before the first native run completes.
        LanguageState state=switching;
        // If the user just pressed Run, carry that submission instead of the previous trace.
        Request request=state==null&&loading?activeRun:null;
        if(state==null&&request==null&&ready()){
            String draft=player.question()!=null&&challenge.lookup("#quiz-answer") instanceof TextField box
                    ?box.getText():null;
            state=new LanguageState(canvas,input,player.index(),player.speed(),chart,
                    graphToggle==null?0:graphToggle.getSelectionModel().getSelectedIndex(),
                    pages.getSelectionModel().getSelectedIndex(),watch.inspector.getSelectionModel().getSelectedIndex(),
                    writing(),player.predicting(),player.playing(),draft,quizVerdict,
                    CppCatalog.sourcePosition(lesson.id(),player.trace(),player.index()),
                    dock.draft(),player.trace().size(),player.frame(),
                    player.index()==0?null:player.trace().at(player.index()-1));
        }
        close();
        if(state!=null)stage.getChildren().remove(canvas);
        return new Transfer(state,request);
    }
    private void resumeAfterLoading(){
        LanguageState state=switching;
        if(state==null)return;
        try {
            dock.restore(state.inputDraft());
            if(state.writing()||state.predict())mode.getSelectionModel().select(state.writing()?2:1);
            if(state.page()>0)pages.getSelectionModel().select(state.page());
            if(state.predict()&&(state.draft()!=null||state.verdict()!=null)&&
                    player.index()+1<player.trace().size()&&player.trace().at(player.index()+1).quiz()!=null){
                if(player.next()==Player.Action.QUIZ){
                    Quiz q=player.question();
                    question();
                    if(state.verdict()!=null){
                        player.reveal();
                        showVerdict(q,state.verdict());
                    }else if(challenge.lookup("#quiz-answer") instanceof TextField box){
                        box.setText(state.draft());
                        box.end();
                    }
                    updateControls();
                }
            }else if(state.playing()&&app.current()==this&&app.isLearning()&&state.page()==0&&
                    !state.writing()&&!watch.editor.breakpoints().contains(player.frame().line())){
                toggle();
            }
        } finally {
            switching=null;
        }
    }
    void present(boolean enabled){
        show(left.getTop(),!enabled);show(displayTitle,enabled);
        if(enabled){pages.getSelectionModel().selectFirst();displayTitle.setText(lesson.name());}
        requestLayout();
    }
    void switchMethod(String id){
        var entry=CodeTop.forProblem(lesson.id()).orElseThrow();
        if(id.equals(lesson.id()))return;
        if(entry.methods().stream().noneMatch(m->m.id().equals(id)))throw new IllegalArgumentException("解法不属于本题");
        pause();
        app.openWithInput(id,input);
    }
    private HBox tools(){
        var zoomOut=icon("minus","缩小 · Ctrl + 滚轮",()->canvas.zoom(1/1.16));
        var zoomIn=icon("plus","放大 · Ctrl + 滚轮",()->canvas.zoom(1.16));
        var fit=icon("fit","复位视图、展开节点 · 拖动画布平移，双击空白复位",canvas::resetView);
        var focus=icon("center","定位当前操作",canvas::focusActive);
        var bars=chartToggle=id(icon("chart","方块或柱状图",()->{}),"chart-toggle");
        if(chart)bars.getStyleClass().add("selected-icon");
        bars.setOnAction(e->{chart=!chart;canvas.setBars(chart);bars.getStyleClass().remove("selected-icon");if(chart)bars.getStyleClass().add("selected-icon");});
        var choices=menu("more","更多视图与相关算法");
        choices.getItems().addAll(item("定位当前步骤",canvas::focusActive),item("展开全部节点",canvas::expandAll),
                item("全屏演示  F11",app::fullscreen),item("显示或隐藏代码",this::toggleCode),
                item("随机输入并播放",dock::random),item("清空输入或操作",dock::clear),new SeparatorMenuItem(),
                item("打开输入示例",this::edit),item("显示题目与样例",()->pages.getSelectionModel().select(QUESTION)),
                item("显示解题思路",()->pages.getSelectionModel().select(GUIDE)));
        var link=app.problem(lesson);
        var tutorial=Tutorial.of(lesson.id());
        tutorial.ifPresent(article->choices.getItems().add(item(article.caption()+" · "+article.title(),()->app.openTutorial(article))));
        var ranked=CodeTop.forProblem(lesson.id());
        var count=CodeTopFrequency.of(lesson.id());
        var rank=label(count.badge(),"ct-badge");
        rank.setId("codetop-rank");
        rank.setMinWidth(USE_PREF_SIZE);
        String details=ranked.map(e->e.description(lesson.id())).orElseGet(count::description);
        rank.setAccessibleText(details);
        hint(rank,details+"\n点击查看题目与样例");
        rank.setOnMouseClicked(e->{if(e.getButton()==javafx.scene.input.MouseButton.PRIMARY)pages.getSelectionModel().select(QUESTION);});
        rank.setStyle("-fx-cursor:hand");
        if(ranked.isEmpty())rank.getStyleClass().add(count.direct()?"outside":"reference");
        var solver=id(style(new MenuButton(),"method-choice","small"),"method-select");
        solver.setMinWidth(0);solver.setFocusTraversable(false);
        ranked.ifPresent(entry->{
            String current=entry.nameOf(lesson.id());
            boolean best=entry.preferred(lesson.id());
            if(!best)rank.getStyleClass().add("variant");
            String caption=(best?"最优解 · ":"解法 · ")+current;
            solver.setText(caption);
            solver.setAccessibleText(caption+"，切换解法");
            solver.setUserData(caption);
            hint(solver,caption+"\n"+lesson.time()+"\n"+lesson.space()+"\n切换解法时沿用已运行的输入和语言，从第一步开始。");
            var menu=new Menu("本题的 "+entry.methods().size()+" 种解法");
            for(var method:entry.methods()){
                String name=(entry.preferred(method.id())?"最优解 · ":"")+method.name();
                var option=item(name,()->switchMethod(method.id()));
                option.setId("solve-"+method.id());
                option.setDisable(lesson.id().equals(method.id()));
                solver.getItems().add(option);
                var copy=item(name,()->switchMethod(method.id()));
                copy.setDisable(option.isDisable());menu.getItems().add(copy);
            }
            choices.getItems().add(0,menu);
        });
        show(solver,ranked.isPresent());
        var panTip=label("拖动平移  ·  滚轮缩放","dim");
        show(panTip,false);
        show(displayTitle,false);displayTitle.setMaxWidth(186);
        var row=style(row(2,displayTitle,zoomOut,zoomIn,fit,focus,bars,spacer(),panTip,solver,rank,link,choices),"canvas-tools");
        var article=tutorial.map(it->app.tutorial(it,"tutorial"));
        article.ifPresent(btn->{
            btn.setText("代码随想录");
            show(btn,false);
            row.getChildren().add(row.getChildren().indexOf(choices),btn);
        });
        boolean binary=Set.of("binary","lower","upper").contains(lesson.id());
        boolean graphMode=(lesson.topics().contains("图论")||lesson.id().equals("compression"))&&
            !Set.of("islands","oranges","word-search").contains(lesson.id());
        toolbarExtra=binary?126:graphMode?106:0;
        show(bars,false);
        row.widthProperty().addListener((o,a,b)->{
            double w=b.doubleValue()-toolbarExtra;
            boolean ct=ranked.isPresent();
            boolean readingLink=article.isPresent()&&w>=(ct?706:575);
            article.ifPresent(btn->show(btn,readingLink));
            show(panTip,!ct&&w>(readingLink?770:648));
            show(rank,w>=(ct?365:278));
            rank.setText(w>=(ct?590:487)?count.heading():count.badge());
            show(solver,ct&&w>=185);
            if(ct){
                solver.setText(w>=565?(String)solver.getUserData():ranked.get().preferred(lesson.id())?"最优解":"解法");
                solver.setMaxWidth(w>=565?Math.min(240,w-386-(readingLink?105:0)):82);
            }
            show(focus,w>=(ct?446:376));show(bars,allowBars&&w>=(ct?475:410));
            link.setContentDisplay(w<(ct?355:333)?ContentDisplay.GRAPHIC_ONLY:w<(ct?497:425)?ContentDisplay.TEXT_ONLY:ContentDisplay.LEFT);
            show(zoomOut,w>=(ct?298:225));show(zoomIn,w>=(ct?298:225));
        });
        if(binary){
            String initial=switch(lesson.id()){case "lower"->"lowerBound";case "upper"->"upperBound";default->"普通查找";};
            var variant=style(new ComboBox<String>(),"small");
            variant.getItems().addAll("普通查找","lowerBound","upperBound");variant.setValue(initial);
            variant.setFocusTraversable(false);variant.setMinWidth(0);
            variant.setOnAction(e->{
                String value=variant.getValue();if(initial.equals(value)||value==null)return;
                variant.setValue(initial);
                app.openWithInput(switch(value){case "lowerBound"->"lower";case "upperBound"->"upper";default->"binary";},input);
            });
            variant.setPrefWidth(125);row.getChildren().addFirst(variant);
        }else if(graphMode){
            var graph=graphToggle=style(combo(List.of("图结构","邻接表","邻接矩阵"),"图结构",s->canvas.setGraphView(s.equals("图结构")?0:s.equals("邻接表")?1:2)),"small");
            show(graph,false);graph.setPrefWidth(104);row.getChildren().addFirst(graph);
        }else if(lesson.id().equals("jump2")){
            var check=layerBreakpoint=new CheckMenuItem("在判断层末时暂停");
            check.setDisable(true);
            choices.setOnShowing(e->check.setSelected(watch.editor.breakpoints().contains(layerLine)));
            check.setOnAction(e->{var s=new HashSet<>(watch.editor.breakpoints());if(check.isSelected())s.add(layerLine);else s.remove(layerLine);watch.editor.setBreakpoints(s);});
            choices.getItems().addFirst(check);
        }
        row.getChildren().add(row.getChildren().size()-1,icon("expand","全屏 · F11",app::fullscreen));
        return row;
    }
    private record Views(boolean bars,boolean graph){}
    private static Views detectViews(Trace trace,boolean checkGraph){
        boolean allowBars=false,allowGraph=false;
        for(int i=0;i<trace.size()&&(!allowBars||checkGraph&&!allowGraph);i++){
            Board board=trace.at(i).board();
            if(!allowBars)for(var lane:board.lanes())if(lane.kind()==Board.Kind.ARRAY||lane.kind()==Board.Kind.HEAP||
                    lane.kind()==Board.Kind.DP||lane.kind()==Board.Kind.DISTANCE){allowBars=true;break;}
            if(checkGraph&&!allowGraph)for(var net:board.networks())if(net.shape()==Board.Shape.GRAPH){allowGraph=true;break;}
        }
        return new Views(allowBars,allowGraph);
    }
    private void setViews(Views views){
        allowBars=views.bars();allowGraph=views.graph();
        if(graphToggle!=null){show(graphToggle,allowGraph);toolbarExtra=allowGraph?106:0;}
        show(chartToggle,allowBars&&viewTools.getWidth()-toolbarExtra>=(CodeTop.forProblem(lesson.id()).isPresent()?475:410));
    }
    void applyTheme(){
        canvas.setLight(app.light);canvas.setReduced(app.reduced);watch.theme();
        if(practice!=null)practice.theme();
    }
    void mode(String value){
        if(!value.equals(mode.getValue())){mode.setValue(value);return;}
        if(!ready()){mode.getSelectionModel().select(0);return;}
        pause();
        player.setPredict(value.startsWith("预测"));
        if(value.startsWith("默写")){
            if(practice==null)practice=new Practice(this);
            setCenter(practice);setBottom(null);return;
        }
        if(practice!=null)practice.save();
        setCenter(panes);setBottom(transport);
        if(player.predicting()&&switching==null)player.seek(0);
        visual();render(false);
    }
    void returnDemo(){mode.getSelectionModel().select(0);if(getCenter()==practice)mode("演示模式");}
    boolean writing(){return practice!=null&&getCenter()==practice;}
    void toggleCode(){
        if(!hidden){
            if(panes.getWidth()>0)divider=panes.getDividerPositions()[0];
            panes.getItems().remove(watch);
        }else{panes.getItems().add(watch);panes.setDividerPositions(divider);}
        hidden=!hidden;
        store.put("prefs","hideCode",hidden);
    }
    private void updateStar(){stars.getStyleClass().remove("favorite");if(store.flag("fav",lesson.id()))stars.getStyleClass().add("favorite");}
    private void star(){
        store.put("fav",lesson.id(),!store.flag("fav",lesson.id()));
        updateStar();app.sidebar.refresh();
        app.toast(store.flag("fav",lesson.id())?"已添加到收藏":"已取消收藏");
    }
    void edit(){
        pause();InputDialog.edit(app.window,lesson,invalid==null?input:invalid).ifPresent(this::runInput);
    }
    void runFromStart(String proposed){
        firstLoad=false; // A solver change requests a new demonstration, including on a reopened tab.
        runInput(proposed);
    }
    void runInput(String proposed){runInput(proposed,false,false);}
    void runInput(String proposed,boolean autoplay,boolean append){
        pause();
        if(task!=null)task.cancel(true);
        if(switching!=null&&(!firstLoad||autoplay||append||!proposed.equals(switching.input())))discardPreview();
        activeRun=new Request(proposed,autoplay,append,firstLoad);
        int current=++ticket;
        loading=true;dock.setDisable(true);mode.setDisable(true);show(cancel,true);show(errorPane,false);
        transport.setDisable(true);stage.setOpacity(switching==null?.5:1);
        sample.setText(switching==null?"正在计算…":"正在对齐 "+languageName()+" 的第 "+(switching.step()+1)+" 步…");
        boolean checkGraph=graphToggle!=null;
        task=app.workers.submit(()->{
            try{
                Trace trace=lesson.algorithm().run(proposed);
                Views views=detectViews(trace,checkGraph);
                Platform.runLater(()->{
                    if(closed||ticket!=current)return;
                    boolean restoreStep=!autoplay&&!append&&firstLoad&&proposed.equals(store.get("input",lesson.id()));
                    boolean readingDuringLoad=firstLoad&&!autoplay&&!append&&pages.getSelectionModel().getSelectedIndex()>0;
                    firstLoad=false;
                    input=proposed;invalid=null;
                    setViews(views);
                    player.load(trace);player.setBreaks(watch.editor.breakpoints());
                    if(layerBreakpoint!=null){
                        layerLine=0;
                        for(int i=0;i<trace.size();i++){
                            Frame frame=trace.at(i);
                            if(frame.op()==Op.COMPARE&&frame.quiz()!=null){layerLine=frame.line();break;}
                        }
                        layerBreakpoint.setDisable(layerLine==0);
                    }
                    transport.bindTrace(trace,watch.editor.breakpoints());
                    if(switching!=null)player.seek(switching.step());
                    else if(restoreStep)player.seek(Math.clamp(store.number("step",lesson.id(),0),0,trace.size()-1));
                    store.put("input",lesson.id(),input);
                    if(append){
                        int pos=trace.size()-1;
                        if(autoplay)while(pos>0&&trace.at(pos).op()!=Op.COMMAND)pos--;
                        player.seek(pos);
                    }
                    dock.setInitial(input);
                    loaded();
                    if(!readingDuringLoad&&(switching==null||switching.page()==0))visual();
                    if(!append&&switching==null)canvas.resetView();
                    render(false);resumeAfterLoading();
                    if(autoplay&&app.current()==this&&app.isLearning()){
                        if(!watch.editor.breakpoints().contains(player.frame().line()))toggle();
                        if(append){dock.data.requestFocus();dock.data.selectAll();}
                        else requestFocus();
                    }
                });
            }catch(Exception|StackOverflowError e){
                Platform.runLater(()->{
                    if(closed||ticket!=current)return;
                    invalid=proposed;
                    discardPreview();
                    loaded();show(errorPane,true);
                    errorText.setText(clean(e)+(ready()?" 已保留上次演示。":""));
                    hint(errorText,errorText.getText());
                });
            }
        });
    }
    private void loaded(){
        activeRun=null;loading=false;dock.setDisable(false);show(cancel,false);mode.setDisable(!ready());transport.setDisable(!ready());stage.setOpacity(1);
        String summary=input.replace("\n","   /   ");
        sample.setText(summary);hint(sample,input+"\n\n"+lesson.format());
    }
    private void cancel(){
        ticket++;if(task!=null)task.cancel(true);
        discardPreview();
        loaded();app.toast("计算已取消");
        if(!ready()){show(errorPane,true);errorText.setText("已取消，请重新选择输入。");}
    }
    private void discardPreview(){
        if(switching==null)return;
        if(switching.writing()){setCenter(panes);setBottom(transport);}
        switching=null;
        canvas.show(Board.EMPTY,false);
        action.setText("准备");position.setText("");explanation.setText("请检查运行环境或重新选择输入。");
        transport.update(0,0,false);
        watch.clearPreview();
        watch.editor.highlight(0);
        watch.explain(0);
    }
    boolean ready(){return player.trace()!=null;}
    private void visual(){pages.getSelectionModel().selectFirst();}
    private void render(boolean animate){
        if(!ready())return;
        quizVerdict=null;
        Frame f=player.frame();
        Frame before=player.index()==0?null:player.trace().at(player.index()-1);
        canvas.setDurationMillis(player.playing()?Controls.motionMillis(player.speed()):260);
        canvas.show(f.board(),animate&&!app.reduced);
        action.setText(f.op().label);
        if(!f.vars().isEmpty()){
            String summary=f.vars().entrySet().stream().filter(e->e.getValue().length()<=18)
                .limit(5).map(e->e.getKey()+"="+displayVariable(e.getKey(),e.getValue())).collect(java.util.stream.Collectors.joining("   "));
            sample.setText(summary.isEmpty()?input.replace("\n","  /  "):summary);
        }else sample.setText(input.replace("\n","  /  "));
        position.setText("L"+f.line());
        result.setText(f.op()==Op.OUTPUT?"= "+player.trace().result():"");
        if(f.op()==Op.OUTPUT)hint(result,player.trace().result());
        explanation.setText(f.explanation());
        hint(explanation,f.explanation());
        ((ScrollPane)description.getChildren().get(1)).setVvalue(0);
        watch.update(f,before);
        show(challenge,false);show(description,true);
        updateControls();
    }
    private void updateControls(){
        if(ready())transport.update(player.index(),player.trace().size(),player.playing());
    }
    private void acted(Player.Action state,boolean animate){
        if(state==Player.Action.NONE)return;
        if(state==Player.Action.QUIZ){render(false);question();updateControls();return;}
        render(animate);
        if(state==Player.Action.BREAK)app.toast("命中断点 · 第 "+player.frame().line()+" 行");
    }
    void pulse(long now){if(ready()&&!loading)acted(player.tick(now),true);}
    void pause(){player.pause();if(transport!=null)updateControls();}
    @Override public void toggle(){
        if(!ready()||loading)return;
        visual();
        if(player.question()!=null){var field=challenge.lookup("#quiz-answer");if(field!=null)field.requestFocus();return;}
        if(player.playing()){pause();return;}
        boolean atEnd=player.index()==player.trace().size()-1;
        player.play();if(atEnd)render(false);else updateControls();
    }
    @Override public void seek(int target){
        if(!ready()||loading)return;
        visual();int prev=player.index();player.seek(target);render(Math.abs(prev-target)==1&&!transport.line.isValueChanging());
    }
    @Override public void step(){
        if(!ready()||loading)return;
        if(player.question()!=null){toggle();return;}
        visual();acted(player.next(),true);
    }
    @Override public void key(){if(ready()&&!loading){visual();acted(player.key(),false);}}
    @Override public void speed(double value){
        player.speed(value);canvas.setDurationMillis(Controls.motionMillis(value));store.put("prefs","speed",value);
    }
    @Override public void reset(){runInput(lesson.examples().getFirst().input());}
    void stepOut(){
        if(!ready()||loading)return;
        int depth=player.frame().stack().size();
        if(depth==0){step();return;}
        for(int i=player.index()+1;i<player.trace().size();i++){
            if(player.trace().at(i).stack().size()<depth){seek(i);return;}
        }
        seek(player.trace().size()-1);
    }
    @Override public void nextBreakpoint(){
        if(!ready()||loading)return;
        Set<Integer> lines=watch.editor.breakpoints();
        for(int i=player.index()+1;i<player.trace().size();i++){
            Frame f=player.trace().at(i);
            if(lines.contains(f.line())&&f.op()!=Op.OUTPUT){
                seek(i);app.toast("已定位到断点 · 第 "+f.line()+" 行");return;
            }
        }
        seek(player.trace().size()-1);
        app.toast(lines.isEmpty()?"尚未设断点，已跳至最后一步":"后面没有断点，已跳至最后一步");
    }
    void jumpLine(int n){
        if(!ready()||loading)return;
        var trace=player.trace();
        for(int i=1;i<=trace.size();i++){
            int j=(player.index()+i)%trace.size();
            if(trace.at(j).line()==n){seek(j);return;}
        }
        watch.explain(n);app.toast("本次执行没有在该行单独记录事件，已保留当前步骤。");
    }
    private void question(){
        Quiz q=player.question();
        if(q==null)return;
        TextField field=id(new TextField(),"quiz-answer");field.setPromptText("输入预测值");field.setMinWidth(40);HBox.setHgrow(field,Priority.ALWAYS);
        Runnable check=()->{
            if(field.getText().isBlank()||player.question()!=q)return;
            boolean ok=q.accepts(field.getText());
            if(!ok)store.wrong(lesson.id(),q.question()+"    回答 "+field.getText()+"    正解 "+q.answer());
            else store.increment("quiz",lesson.id(),1);
            player.reveal();
            showVerdict(q,ok);
        };
        var button=btn("提交",check,"primary","small");
        field.setOnAction(e->check.run());
        var skip=btn("跳过",()->{player.reveal();step();},"flat","small");
        var choices=row(6,field,button,skip);
        var options=switch(q.answer()){
            case "true","false" -> List.of("是","否");
            case "<","=",">" -> List.of("<","=",">");
            default -> List.<String>of();
        };
        if(!options.isEmpty()){
            for(int i=0;i<options.size();i++){
                String choice=options.get(i);
                var pick=id(btn(choice,()->{field.setText(choice);check.run();},"soft","small","bold"),"quiz-choice-"+i);
                pick.setPrefWidth(41);
                choices.getChildren().add(i,pick);
            }
            field.setPromptText("或输入");
        }
        challenge.getChildren().setAll(para("预测下一步    "+q.question(),"bold"),choices);
        show(description,false);show(challenge,true);field.requestFocus();
    }
    private void showVerdict(Quiz q,boolean ok){
        quizVerdict=ok;
        var verdict=label(ok?"回答正确":"再想一想",ok?"green":"gold","bold");
        var b=id(btn("查看这一步",this::step,"primary","small"),"quiz-reveal");
        String answer=switch(q.answer()){case "true"->"是";case "false"->"否";default->q.answer();};
        challenge.getChildren().setAll(row(7,verdict,label("答案  "+answer,"mono"),spacer(),b),para(q.reason(),"small"));
    }
    void save(){
        if(pendingNote!=null)store.put("notes",lesson.id(),pendingNote);
        if(practice!=null)practice.save();
        if(!hidden&&panes.getWidth()>0&&getCenter()==panes)app.savePosition("code",panes.getDividerPositions()[0]);
        if(ready()&&!loading)store.put("step",lesson.id(),player.index());
    }
    void resetLayout(){
        if(hidden)toggleCode();
        divider=.575;panes.setDividerPositions(divider);watch.resetLayout();canvas.resetView();
    }
    void abandon(){closed=true;ticket++;pause();if(task!=null)task.cancel(true);if(practice!=null)practice.stop();}
    void close(){
        save();closed=true;ticket++;pause();if(task!=null)task.cancel(true);
        if(practice!=null)practice.stop();
    }
}
