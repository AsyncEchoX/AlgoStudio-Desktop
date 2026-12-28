package cn.algostudio.desktop;

import cn.algostudio.core.*;
import cn.algostudio.debugger.JavaEditor;
import javafx.geometry.*;
import javafx.scene.Node;
import javafx.scene.control.*;
import javafx.scene.input.MouseButton;
import javafx.scene.input.MouseEvent;
import javafx.scene.layout.*;
import java.util.*;
import static cn.algostudio.desktop.Fx.*;

final class WatchPane extends BorderPane {
    final JavaEditor editor=new JavaEditor();
    final TabPane inspector=new TabPane();
    private final VBox variables=new VBox(),calls=new VBox(),refs=new VBox();
    private final TextArea console=new TextArea();
    private final Label line=label("","dim","mono");
    private final Label detail=para("","small","muted");
    private final StudyView owner;
    private final SplitPane split;
    private final Button collapse=id(btn("",this::toggleInspector,"flat","small","watch-toggle"),"toggle-inspector");
    private final Region arrow=glyph("down");
    private boolean folded;
    private boolean positionPending;
    private double ratio;
    final ComboBox<String> mode;
    final MenuButton language;
    private final Tab stack;
    private final CheckMenuItem comments=new CheckMenuItem("代码行内显示中文讲解");
    private final Set<Integer> allBreakpoints=new TreeSet<>();
    private boolean installing,showingMain;
    private Frame current,prior;
    private final Set<String> expanded=new HashSet<>();
    private final List<VariableRow> rows=new ArrayList<>();
    private static final class VariableRow extends HBox {
        final Label name=label("","mono","blue");
        final Label value=label("","mono"),change=label("变化","small","gold");
        VariableRow(){
            super(9);setAlignment(Pos.CENTER_LEFT);getStyleClass().add("row-line");
            name.setPrefWidth(113);name.setMinWidth(45);
            widthProperty().addListener((o,a,b)->name.setPrefWidth(Math.clamp(b.doubleValue()*.35,88,195)));
            change.setMinWidth(USE_PREF_SIZE);value.setMaxWidth(Double.MAX_VALUE);
            HBox.setHgrow(value,Priority.ALWAYS);getChildren().setAll(name,value,change);
        }
        void set(String key,String next,String old){
            name.setText(key);value.setText(next);
            boolean changed=old!=null&&!old.equals(next);
            if(changed!=value.getStyleClass().contains("gold")){
                if(changed)value.getStyleClass().add("gold");else value.getStyleClass().remove("gold");
            }
            show(change,changed);
            hint(value,changed?"上一步  "+old+"\n当前值  "+next:next);hint(name,key);
        }
    }
    WatchPane(StudyView owner){
        this.owner=owner;
        style(this,"panel");
        setMinWidth(235);setMinHeight(150);
        editor.setLanguage(owner.language);editor.setEditable(false);
        var wrap=new CheckMenuItem("长行自动换行");
        wrap.setSelected(!owner.store.flag("prefs","noWrap"));
        editor.setWrapText(wrap.isSelected());
        wrap.setOnAction(e->{
            editor.setWrapText(wrap.isSelected());owner.store.put("prefs","noWrap",!wrap.isSelected());
        });
        editor.onLine(this::explain);
        editor.addEventHandler(javafx.scene.input.MouseEvent.MOUSE_CLICKED,e->{
            if(e.getButton()==javafx.scene.input.MouseButton.PRIMARY && e.getClickCount()==2
                    &&e.getX()>52&&owner.ready())owner.jumpLine(editor.currentLine());
        });
        long lastLine=owner.lesson.acm().lines().count();
        for(String value:owner.store.get("breaks",owner.languageKey()).split(",")){
            try{int n=Integer.parseInt(value);if(n>0&&n<=lastLine)allBreakpoints.add(n);}catch(NumberFormatException ignored){}
        }
        editor.onBreakpoints(s->{
            owner.player.setBreaks(s);
            if(owner.transport!=null)owner.transport.markBreakpoints(s);
            if(installing||owner.closed)return;
            // Keep breakpoints in the input adapter when the shorter Solution is shown.
            if(showingMain)allBreakpoints.clear();
            else {
                long visible=owner.lesson.solution().lines().count();
                allBreakpoints.removeIf(line->line<=visible);
            }
            allBreakpoints.addAll(s);
            owner.store.put("breaks",owner.languageKey(),String.join(",",allBreakpoints.stream().map(String::valueOf).toList()));
        });
        String main=switch(owner.language){case JAVA->"ACM · Main";case CPP->"ACM · main";case PYTHON->"ACM · main.py";};
        mode=style(combo(List.of("Solution",main),owner.store.flag("prefs","acm")?main:"Solution",s->{
            owner.store.put("prefs","acm",s.startsWith("ACM"));source(s.startsWith("ACM"));
        }),"small");
        mode.setPrefWidth(owner.language==Language.PYTHON?128:114);mode.setMinWidth(82);
        var actions=id(menu("more","代码选项"),"source-options");
        comments.setId("inline-notes");
        comments.setSelected(owner.store.flag("prefs","comments"));
        comments.setOnAction(e->{owner.store.put("prefs","comments",comments.isSelected());source(mode.getValue().startsWith("ACM"));});
        actions.getItems().addAll(wrap,comments,
            item("在代码实验室运行或调试…",()->owner.app.toLab(owner.lesson.acm(),owner.input)),
            item("导出当前 ."+owner.language.extension(),()->owner.app.exportSource(editor.getCode())),
            item("在代码中查找",editor::find),
            item("跳到该行下一次执行",()->owner.jumpLine(editor.currentLine())),
            item("跳到下个断点  F9",owner::nextBreakpoint),
            item("清除本课断点",()->{allBreakpoints.clear();editor.setBreakpoints(Set.of());}));
        var debug=id(action("break","逐行调试",this::debug,"soft","small"),"debug-source");
        hint(debug,"带上当前输入与断点，以 "+owner.language.debugger()+" 调试完整程序");
        language=id(style(new MenuButton(owner.language.label()),"source-language","small"),"source-language");
        language.setFocusTraversable(false);language.setMinWidth(owner.language==Language.PYTHON?76:61);
        language.setAccessibleText("切换代码语言，当前 "+owner.languageName());
        hint(language,"切换 Java、C++ 或 Python，保持当前输入和步骤");
        for(Language candidate:Language.values()){
            var entry=new RadioMenuItem(candidate.display());
            entry.setSelected(candidate==owner.language);
            entry.setOnAction(e->{entry.setSelected(candidate==owner.language);owner.app.switchLanguage(candidate);});
            language.getItems().add(entry);
        }
        var bar=style(row(5,language,mode,spacer(),line,debug,actions),"toolstrip");
        bar.widthProperty().addListener((o,a,b)->{
            double w=b.doubleValue()-(owner.language==Language.PYTHON?28:0);
            debug.setContentDisplay(w<410?ContentDisplay.GRAPHIC_ONLY:ContentDisplay.LEFT);
            show(debug,w>=294);show(line,w>=336);
        });
        var code=new BorderPane(editor);
        code.setTop(bar);code.setMinHeight(100);
        collapse.setGraphic(arrow);collapse.setGraphicTextGap(4);
        collapse.setMinWidth(USE_PREF_SIZE);
        HBox.setHgrow(detail,Priority.ALWAYS);
        var note=style(row(6,detail,collapse),"tinted");
        note.setPadding(new Insets(2,6,2,10));detail.setMaxHeight(54);
        code.setBottom(note);
        console.setEditable(false);console.setWrapText(true);
        console.getStyleClass().add("mono");
        inspector.setId("watch-inspector");inspector.setMinHeight(70);
        stack=tab("调用栈",scroll(calls));
        inspector.getTabs().addAll(tab("变量",scroll(variables)),stack,tab("引用",scroll(refs)),tab("控制台",console));
        inspector.getSelectionModel().selectedIndexProperty().addListener((o,a,b)->refresh());
        split=id(style(new SplitPane(code){
            @Override protected void layoutChildren(){
                super.layoutChildren();
                // When a folded, inactive tab reopens, JavaFX may redistribute the old
                // pixel heights on its first layout. Reapply the user's ratio before paint.
                if(positionPending&&!folded&&getHeight()>180&&!getDividers().isEmpty()){
                    positionPending=false;
                    if(Math.abs(getDividerPositions()[0]-ratio)*getHeight()>1){
                        setDividerPositions(ratio);
                        super.layoutChildren();
                    }
                }
            }
        },"watch-split"),"watch-split");
        split.setOrientation(Orientation.VERTICAL);split.setMinSize(0,0);
        split.addEventFilter(MouseEvent.MOUSE_RELEASED,e->{
            if(e.getButton()==MouseButton.PRIMARY&&onDivider(e))rememberHeight();
        });
        split.addEventFilter(MouseEvent.MOUSE_CLICKED,e->{
            if(e.getButton()==MouseButton.PRIMARY&&e.getClickCount()==2&&onDivider(e)){
                toggleInspector();e.consume();
            }
        });
        restoreLayout();
        setCenter(split);
        source(mode.getValue().startsWith("ACM"));
    }
    private void debug(){
        if(!owner.ready()||owner.loading)return;
        Set<Integer> marks=Set.copyOf(allBreakpoints);
        if(marks.isEmpty()){
            var trace=owner.player.trace();
            for(int i=0;i<trace.size();i++){
                var f=trace.at(i);
                if(f.op()!=Op.START&&f.op()!=Op.OUTPUT&&f.line()>0){marks=Set.of(f.line());break;}
            }
        }
        owner.app.loadLab(owner.lesson.acm(),owner.input+"\n",marks,true);
    }
    private boolean onDivider(MouseEvent event){
        for(Node n=event.getTarget() instanceof Node target?target:null;n!=null&&n!=split;n=n.getParent())
            if(n.getParent()==split&&n.getStyleClass().contains("split-pane-divider"))return true;
        return false;
    }
    void toggleInspector(){
        owner.store.put("prefs","watchHidden",!folded);
        applyLayout(!folded,ratio);
    }
    void restoreLayout(){
        applyLayout(owner.store.flag("prefs","watchHidden"),owner.app.position("watch",.68));
    }
    private void applyLayout(boolean hide,double position){
        folded=hide;ratio=position;positionPending=!hide;
        if(hide)split.getItems().remove(inspector);
        else{
            if(!split.getItems().contains(inspector))split.getItems().add(inspector);
            split.setDividerPositions(ratio);
        }
        collapse.setText(hide?"展开面板":"收起");
        arrow.setRotate(hide?180:0);
        String name=(hide?"展开":"收起")+"变量、调用栈、引用与控制台";
        collapse.setAccessibleText(name);
        hint(collapse,name+"  Ctrl+J"+(hide?"":"\n上下拖动分隔条可调高度，双击分隔条也可收起。"));
        if(!hide)refresh();
    }
    void resetLayout(){
        owner.store.put("prefs","watchHidden",false);
        owner.app.savePosition("watch",.68);
        applyLayout(false,.68);
    }
    // Persist only explicit adjustments. A tab's transient layout must never
    // replace the user's chosen position during autosave or a language swap.
    private void rememberHeight(){
        if(!folded&&!positionPending&&split.getHeight()>180&&owner.app.current()==owner){
            ratio=split.getDividerPositions()[0];
            owner.app.savePosition("watch",ratio);
        }
    }
    void source(boolean acm){
        var origin=editor.highlightBounds();
        String code=acm?owner.lesson.acm():owner.lesson.solution();
        if(comments.isSelected()){
            String comment=owner.language==Language.PYTHON?"  # ":"  // ";
            String[] lines=code.split("\n",-1);
            owner.lesson.notes().forEach((n,text)->{
                if(n>0&&n<=lines.length&&!text.isBlank()&&!lines[n-1].isBlank())
                    lines[n-1]+=comment+text.replace('\n',' ').replace('\r',' ');
            });
            code=String.join("\n",lines);
        }
        installing=true;showingMain=acm;
        try{editor.setCode(code);editor.setBreakpoints(allBreakpoints);}
        finally{installing=false;}
        if(owner.ready())update(owner.player.frame(),prior);
        else if(owner.watch!=null)owner.previewSource();
        origin.ifPresent(b -> editor.slideFrom(b,owner.player.stepMillis()));
    }
    void explain(int n){
        line.setText("L"+n);
        String message=owner.lesson.notes().get(n);
        if(message==null)message=owner.ready()?owner.player.frame().explanation():"单击代码查看逐行讲解，单击行号设置断点。";
        detail.setText(message);
        hint(detail,message);
    }
    void update(Frame f,Frame before){
        editor.highlight(f.line(),owner.player.stepMillis());
        explain(f.line());
        inspect(f,before);
    }
    /** Preserve the current board's data until the new interpreter has verified its result. */
    void inspect(Frame f,Frame before){
        current=f;prior=before;
        stack.setText("调用栈"+(f.stack().isEmpty()?"":" "+f.stack().size()));
        refresh();
    }
    void clearPreview(){
        current=prior=null;stack.setText("调用栈");
        variables.getChildren().clear();calls.getChildren().clear();refs.getChildren().clear();console.clear();
    }
    private void refresh(){
        if(folded||current==null)return;
        switch(inspector.getSelectionModel().getSelectedIndex()){
            case 0->variables(current,prior);
            case 1->calls(current);
            case 2->references(current);
            case 3->console(current);
            default->{}
        }
    }
    private void variables(Frame f,Frame before){
        var children=variables.getChildren();
        if(f.vars().isEmpty()){
            if(children.isEmpty()||children.getFirst() instanceof VariableRow)
                children.setAll(empty("执行到赋值语句时，这里会显示变量。"));
            return;
        }
        if(!children.isEmpty()&&!(children.getFirst() instanceof VariableRow))children.clear();
        int i=0;
        for(var entry:f.vars().entrySet()){
            if(rows.size()<=i)rows.add(new VariableRow());
            var row=rows.get(i);
            if(children.size()<=i)children.add(row);
            String key=entry.getKey();
            row.set(key,owner.displayVariable(key,entry.getValue()),before==null?null:owner.displayVariable(key,before.vars().get(key)));
            i++;
        }
        if(children.size()>i)children.remove(i,children.size());
    }
    private void calls(Frame f){
        calls.getChildren().clear();
        if(f.returned()!=null)addCall(f.returned(),true,f.stack().size()+1,true);
        if(f.stack().isEmpty()&&f.returned()==null)calls.getChildren().add(empty("当前没有活动的递归调用。"));
        for(int i=f.stack().size()-1;i>=0;i--)addCall(f.stack().get(i),false,i+1,i==f.stack().size()-1);
    }
    private void addCall(Call c,boolean returned,int depth,boolean selected){
        String key=c.name()+":"+depth;
        // A preview can come from a language with different call-site line numbers.
        boolean verified=owner.ready();
        String title=(returned?"已返回   ":"#"+depth+"   ")+c.name()+"("+c.args()+")"+(verified?"   ·   L"+c.line():"");
        var t=new TitledPane();t.setExpanded(false);t.setAnimated(false);t.setText(title);hint(t,title);
        t.setMinWidth(0);t.setMaxWidth(Double.MAX_VALUE);
        t.expandedProperty().addListener((o,a,b)->{
            if(!b){expanded.remove(key);return;}
            if(!returned&&!selected)expanded.add(key);
            if(t.getContent()!=null)return;
            String ls=c.locals().entrySet().stream().map(e->e.getKey()+" = "+owner.displayVariable(e.getKey(),e.getValue())).collect(java.util.stream.Collectors.joining("\n"));
            var body=new VBox(4,para("参数   "+(c.args().isBlank()?"无":c.args()),"small"),
                    para(ls.isBlank()?"尚无局部变量":ls,"small","mono","muted"),
                    para(returned?"返回值   "+(c.result().isEmpty()?"空字符串":owner.displayReturn(c.result())):"执行中","small",returned?"green":"dim"));
            if(verified){
                var site=btn("查看调用位置  L"+c.line(),()->{owner.pause();editor.highlight(c.line());explain(c.line());},"small","soft");
                hint(site,"查看调用者源码，时间轴保持不动。继续播放后自动跟随。");
                body.getChildren().add(site);
            }
            t.setContent(body);
        });
        t.setExpanded(selected||expanded.contains(key));
        calls.getChildren().add(t);
    }
    private void references(Frame f){
        refs.getChildren().clear();
        for(Board.Network n:f.board().networks()){
            refs.getChildren().add(empty(n.name()+"   ·   "+n.nodes().size()+" 个节点"));
            for(var p:n.pointers().entrySet())refs.getChildren().add(empty(p.getKey()+" → @"+p.getValue()));
            for(var e:n.edges())refs.getChildren().add(empty("@"+e.from()+"   "+e.label()+(e.directed()?" → ":" ↔ ")+"@"+e.to()));
        }
        for(var a:f.board().lanes()) {
            refs.getChildren().add(empty(a.name()+"  "+a.values().size()+" 项  "+a.pointers()));
        }
        if(refs.getChildren().isEmpty())refs.getChildren().add(empty("此步没有节点引用。"));
    }
    private void console(Frame f){
        if(!owner.ready()){
            console.setText("输入\n"+owner.input+"\n\n正在核验 "+owner.languageName()+" 的运行结果…");
            return;
        }
        console.setText("输入\n"+owner.input+"\n\n"+(f.op()==Op.OUTPUT?"输出\n"+owner.player.trace().result():"当前步骤\n"+f.explanation())+
                "\n\n已记录 "+f.stats().events()+" 次操作 · 比较 "+f.stats().comparisons()+" · 交换 "+f.stats().swaps()+" · 最大深度 "+f.stats().maxDepth());
    }
    private Node empty(String s){return style(para(s,"muted","small"),"row-line");}
    void theme(){editor.setReduced(owner.app.reduced);editor.setLight(owner.app.light);editor.setFontSize(owner.app.fontSize);}
}
