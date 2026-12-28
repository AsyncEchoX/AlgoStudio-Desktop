package cn.algostudio.desktop;

import cn.algostudio.core.*;
import cn.algostudio.engine.Player;
import cn.algostudio.debugger.JavaEditor;
import cn.algostudio.library.Catalog;
import cn.algostudio.library.CppCatalog;
import cn.algostudio.renderer.VisualBoard;
import javafx.application.Platform;
import javafx.geometry.*;
import javafx.scene.control.*;
import javafx.scene.layout.*;
import java.util.*;
import java.util.concurrent.Future;
import static cn.algostudio.desktop.Fx.*;

/** Two algorithms share input and a step index, never wall-clock timing. */
final class Comparison extends BorderPane implements Controls.Target {
    record Pair(String title,String a,String b){
        public String toString(){return title;}
    }
    static final List<Pair> PAIRS=List.of(
        new Pair("冒泡排序  /  快速排序","bubble","quick"),
        new Pair("快速排序  /  归并排序","quick","merge"),
        new Pair("顺序查找  /  二分查找","linear","binary"),
        new Pair("暴力递归  /  记忆化搜索","rob-rec","rob-memo"),
        new Pair("图遍历 · DFS  /  BFS","dfs","bfs"),
        new Pair("普通递归  /  动态规划","rob-rec","rob"),
        new Pair("朴素窗口最大值  /  单调队列","window-slow","window-max"),
        new Pair("动态规划  /  滚动变量","rob","rob-opt"),
        new Pair("lowerBound  /  upperBound","lower","upper")
    );
    private final AlgoStudio app;
    final Controls controls;
    private final Player clock=new Player();
    private final Side a,b;
    private final CheckBox codeToggle=new CheckBox("同步代码");
    private final NavigableSet<Integer> stops=new TreeSet<>();
    private final ComboBox<Pair> list;
    private final Label message=label("","small","muted");
    private final Button cancel;
    private int ticket;
    private Future<?> task;
    private String input;
    private boolean busy,stale;
    private record Preview(int index,CppCatalog.SourcePosition left,CppCatalog.SourcePosition right,boolean playing){}
    private Preview preview;
    Comparison(AlgoStudio app){
        this.app=app;style(this,"panel");
        a=new Side();b=new Side();
        clock.speed(app.savedSpeed());
        controls=new Controls(this,app.savedSpeed());controls.setDisable(true);
        List<Pair> ready=PAIRS.stream().filter(x->exists(x.a)&&exists(x.b)).toList();
        list=combo(ready,ready.getFirst(),s->reset());list.setPrefWidth(240);
        var data=action("input","共同输入",this::edit,"soft");
        cancel=btn("取消计算",this::cancel,"flat");
        HBox.setHgrow(message,Priority.ALWAYS);message.setMaxWidth(Double.MAX_VALUE);
        codeToggle.setFocusTraversable(false);
        codeToggle.setSelected(app.store.flag("prefs","compareCode"));
        codeToggle.setOnAction(e->showSources(codeToggle.isSelected()));
        hint(codeToggle,"展开两份源码。单击行号可暂停双方，F9 到下个断点。");
        a.showCode(codeToggle.isSelected());b.showCode(codeToggle.isSelected());
        var header=style(row(10,label("算法对比","section"),list,data,message,cancel,codeToggle),"toolstrip");
        var note=para("每一步两侧各推进一条教学事件，先结束的一侧保留结果。只统计已记录的操作，动画时长不代表真实性能。","small","muted");
        note.setPadding(new Insets(8,14,8,14));
        hint(list,note.getText());
        heightProperty().addListener((o,old,h)->show(note,h.doubleValue()>=440));
        setTop(new VBox(header,note));
        var split=new SplitPane(a,b);split.setDividerPositions(.5);
        setCenter(split);setBottom(controls);
        theme();reset();
    }
    private static boolean exists(String id){return Catalog.all().stream().anyMatch(l->l.id().equals(id));}
    int index(){return clock.index();}
    boolean ready(){return !stale&&!busy&&a.trace!=null&&b.trace!=null;}
    boolean playing(){return clock.playing();}
    Trace result(boolean left){return (left?a:b).trace;}
    JavaEditor source(boolean left){return (left?a:b).editor;}
    void showSources(boolean enabled){
        app.store.put("prefs","compareCode",enabled);codeToggle.setSelected(enabled);
        a.showCode(enabled);b.showCode(enabled);mark();
        if(ready())render(false);
    }
    private void mark(){
        stops.clear();
        if(ready()&&codeToggle.isSelected()){
            for(Side side:List.of(a,b)){
                var points=side.editor.breakpoints();
                if(points.isEmpty())continue;
                for(int i=0;i<side.trace.size();i++){
                    var f=side.trace.at(i);if(f.op()!=Op.OUTPUT&&points.contains(f.line()))stops.add(i);
                }
            }
        }
        controls.markPositions(stops);
    }
    @Override public void nextBreakpoint(){
        if(!ready())return;
        Integer target=stops.higher(index());
        seek(target==null?Integer.MAX_VALUE:target);
        app.toast(target==null?"此后没有断点，已跳到对比结果":"两侧已停在第 "+(target+1)+" 步");
    }
    void choose(int pair){list.setValue(PAIRS.get(pair));}
    void theme(){for(Side s:List.of(a,b)){
        s.board.setLight(app.light);s.board.setReduced(app.reduced);
        s.editor.setReduced(app.reduced);s.editor.setLight(app.light);s.editor.setFontSize(app.fontSize);
    }}
    void pause(){
        clock.pause();
        if(preview!=null&&preview.playing())preview=new Preview(preview.index(),preview.left(),preview.right(),false);
        update();
    }
    void pulse(long nanos){
        if(busy||clock.tick(nanos)==Player.Action.NONE)return;
        if(stops.contains(index())){clock.pause();app.toast("对比命中断点，已暂停双方。");}
        render(true);
    }
    void edit(){
        pause();
        InputDialog.edit(app.window,app.course(list.getValue().a),input).ifPresent(this::generate);
    }
    private void cancel(){
        ticket++;if(task!=null)task.cancel(true);
        if(preview!=null){preview=null;a.clear();b.clear();}
        busy=false;show(cancel,false);
        controls.setDisable(true);message.setText("已取消 · 可重设共同输入");
    }
    void close(){cancel();clock.pause();}
    void activate(){if(stale)languageChanged(true);}
    void languageChanged(boolean active){
        // A hidden comparison must not spawn two extra interpreters per language change.
        stale=!active;
        if(stale){
            if(busy){ticket++;if(task!=null)task.cancel(true);}
            return;
        }
        if(input==null){reset();return;}
        Pair pair=list.getValue();
        Preview state=ready()?new Preview(index(),a.position(pair.a),b.position(pair.b),clock.playing()):preview;
        generate(input,state);
    }
    @Override public void reset(){
        var pair=list.getValue();
        if(pair!=null)generate(Catalog.get(pair.a).examples().getFirst().input());
    }
    void generate(String value){generate(value,null);}
    private void generate(String value,Preview state){
        if(task!=null)task.cancel(true);
        clock.pause();update();busy=true;preview=state;controls.setDisable(true);show(cancel,true);
        int job=++ticket;
        Pair pair=list.getValue();input=value;
        message.setText(state==null?"正在计算两条轨迹…":"正在对齐 "+app.languageName()+" 的第 "+(state.index()+1)+" 步…");
        Lesson la=app.course(pair.a), lb=app.course(pair.b);
        if(state==null){a.clear();b.clear();}
        else{a.preview(la,state.left());b.preview(lb,state.right());}
        mark();
        task=app.workers.submit(()->{
            try{
                Trace ta=la.algorithm().run(value),tb=lb.algorithm().run(value);
                Platform.runLater(()->{
                    if(job!=ticket)return;
                    busy=false;show(cancel,false);controls.setDisable(false);
                    a.load(la,ta,state!=null);b.load(lb,tb,state!=null);
                    clock.load(ta.size()>=tb.size()?ta:tb);clock.seek(state==null?0:state.index());
                    controls.bindComparison(ta,tb);mark();
                    if(preview!=null&&preview.playing()&&!stops.contains(index()))clock.play();
                    preview=null;
                    message.setText(value.replace("\n","   /   "));
                    hint(message,value);render(false);
                });
            }catch(Exception e){
                Platform.runLater(()->{
                    if(job!=ticket)return;
                    busy=false;show(cancel,false);message.setText(clean(e));hint(message,clean(e));
                    if(preview!=null){preview=null;a.clear();b.clear();}
                    a.text.setText("请检查两侧共同输入。"+clean(e));b.text.setText("修改共同输入后重新执行。");
                });
            }
        });
    }
    @Override public void toggle(){
        if(controls.isDisabled())return;
        if(clock.playing())clock.pause();else clock.play();
        render(false);
    }
    @Override public void seek(int i){if(!controls.isDisabled()){app.toast("");clock.seek(i);render(false);}}
    @Override public void step(){if(!controls.isDisabled()){clock.next();render(true);}}
    @Override public void key(){
        if(controls.isDisabled())return;
        int next=clock.index()+1;
        while(next<clock.trace().size()-1&&!a.key(next)&&!b.key(next))next++;
        seek(next);
    }
    @Override public void speed(double d){
        clock.speed(d);app.store.put("prefs","speed",d);
        for(Side side:List.of(a,b))side.board.setDurationMillis(Controls.motionMillis(d));
    }
    private void update(){if(clock.trace()!=null)controls.update(clock.index(),clock.trace().size(),clock.playing());}
    private void render(boolean animate){
        for(var side:List.of(a,b))side.render(clock.index(),animate);
        update();
    }
    private final class Side extends BorderPane {
        final VisualBoard board=new VisualBoard();
        final JavaEditor editor=new JavaEditor();
        final SplitPane split=new SplitPane(board);
        private String program="",breakpointKey="";
        private boolean replacing;
        private double ratio=.63;
        final Label title=label("","subtitle"),step=label("","small","mono","muted");
        final Label text=para("","prose"),counts=para("","small","mono","blue");
        Trace trace;
        Side(){
            setMinSize(260,160);style(this,"canvas");board.setMinSize(30,65);
            setTop(style(row(8,title,spacer(),step,icon("fit","复位视图",board::resetView)),"toolstrip"));
            editor.setEditable(false);editor.setWrapText(true);editor.setMinSize(0,65);
            editor.onBreakpoints(lines->{
                if(replacing||breakpointKey.isEmpty())return;
                app.store.put("compareBreaks",breakpointKey,lines.stream().sorted().map(String::valueOf).collect(java.util.stream.Collectors.joining(",")));
                mark();
            });
            editor.addEventHandler(javafx.scene.input.MouseEvent.MOUSE_CLICKED,e->{
                if(e.getButton()==javafx.scene.input.MouseButton.PRIMARY&&e.getClickCount()==2&&e.getX()>52&&ready()){
                    int line=editor.currentLine();
                    for(int offset=1;offset<=trace.size();offset++){
                        int next=(Math.min(index(),trace.size()-1)+offset)%trace.size();
                        if(trace.at(next).line()==line&&trace.at(next).op()!=Op.OUTPUT){seek(next);return;}
                    }
                    app.toast("这次对比没有为该行单独记录事件。");
                }
            });
            split.setOrientation(Orientation.VERTICAL);split.setMinSize(0,90);
            setCenter(split);
            var area=scroll(text);area.setPrefHeight(64);area.setMaxHeight(82);
            var v=style(new VBox(7,counts,new Separator(),area),"composition");v.setMinHeight(100);
            heightProperty().addListener((o,old,h)->{
                boolean compact=h.doubleValue()<340;
                area.setPrefHeight(compact?29:64);
                v.setMinHeight(compact?56:100);
                text.getStyleClass().remove(compact?"prose":"small");
                if(!text.getStyleClass().contains(compact?"small":"prose"))text.getStyleClass().add(compact?"small":"prose");
            });
            setBottom(v);
        }
        void clear(){
            trace=null;title.setText("");counts.setText("");text.setText("");step.setText("");
            editor.highlight(0);board.show(Board.EMPTY,false);editor.setVisible(false);
        }
        void showCode(boolean enabled){
            if(enabled&&split.getItems().size()==1){
                split.getItems().add(editor);split.setDividerPositions(ratio);
                if(!program.isBlank()&&!editor.getCode().equals(program))installSource();
            }else if(!enabled&&split.getItems().size()>1){
                ratio=split.getDividerPositions()[0];split.getItems().remove(editor);
            }
        }
        CppCatalog.SourcePosition position(String id){
            return CppCatalog.sourcePosition(id,trace,Math.min(index(),trace.size()-1));
        }
        void preview(Lesson l,CppCatalog.SourcePosition position){
            int line=position.line(app.language);
            var origin=editor.highlightBounds();
            setSource(l);
            if(codeToggle.isSelected()){
                editor.setVisible(true);editor.highlight(line);
                origin.ifPresent(b -> editor.slideFrom(b,clock.stepMillis()));
            }
            step.setText("L"+line);
            text.setText(l.notes().getOrDefault(line,"正在核验 "+app.languageName()+" 的运行结果…"));
            trace=null;
        }
        void load(Lesson l,Trace t,boolean keepView){
            trace=t;title.setText(l.name());if(!keepView)board.resetView();
            setSource(l);
        }
        private void setSource(Lesson l){
            String key=l.id()+app.language.suffix();
            if(!breakpointKey.equals(key)||!program.equals(l.solution())){
                program=l.solution();breakpointKey=key;installSource();
            }
        }
        private void installSource(){
            if(breakpointKey.isBlank())return;
            replacing=true;
            try{
                var lines=new TreeSet<Integer>();
                for(String line:app.store.get("compareBreaks",breakpointKey).split(",")){
                    try{int n=Integer.parseInt(line);if(n>0)lines.add(n);}catch(NumberFormatException ignored){}
                }
                editor.setLanguage(app.language);
                editor.setCode(codeToggle.isSelected()?program:"");
                if(codeToggle.isSelected())editor.setBreakpoints(lines);
            }finally{replacing=false;}
        }
        boolean key(int index){return index<trace.size() && trace.at(index).quiz()!=null;}
        void render(int i,boolean animate){
            Frame f=trace.at(Math.min(trace.size()-1,i));
            board.setDurationMillis(clock.playing()?Controls.motionMillis(clock.speed()):260);board.show(f.board(),animate);
            if(codeToggle.isSelected()){
                editor.setVisible(true);editor.highlight(f.line(),clock.stepMillis());
            }
            step.setText("L"+f.line()+"    "+f.number()+" / "+trace.size()+(f.op()==Op.OUTPUT?"  完成":""));
            Stats s=f.stats();
            counts.setText("比较 "+s.comparisons()+"   交换 "+s.swaps()+"   数组访问 "+s.accesses()+"   事件 "+s.events()+
                    "\n递归调用 "+s.calls()+"   最大深度 "+s.maxDepth()+"   状态计算 "+s.states());
            text.setText(f.op().label+"    "+f.explanation());hint(text,f.explanation());
        }
    }
}
