package cn.algostudio.desktop;

import cn.algostudio.core.*;
import cn.algostudio.debugger.JavaEditor;
import javafx.geometry.*;
import javafx.scene.Node;
import javafx.scene.control.*;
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
    final ComboBox<String> mode;
    final MenuButton language;
    private final Tab stack;
    private final CheckMenuItem comments=new CheckMenuItem("代码行内显示中文讲解");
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
        editor.setCpp(owner.cpp);editor.setEditable(false);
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
        editor.onBreakpoints(s->{
            owner.player.setBreaks(s);
            if(owner.transport!=null)owner.transport.markBreakpoints(s);
            if(!owner.loading)owner.store.put("breaks",owner.languageKey(),String.join(",",s.stream().sorted().map(String::valueOf).toList()));
        });
        String main=owner.cpp?"ACM · main":"ACM · Main";
        mode=style(combo(List.of("Solution",main),owner.store.flag("prefs","acm")?main:"Solution",s->{
            owner.store.put("prefs","acm",s.startsWith("ACM"));source(s.startsWith("ACM"));
        }),"small");
        mode.setPrefWidth(114);mode.setMinWidth(82);
        var actions=menu("more","代码选项");
        comments.setSelected(owner.store.flag("prefs","comments"));
        comments.setOnAction(e->{owner.store.put("prefs","comments",comments.isSelected());source(mode.getValue().startsWith("ACM"));});
        actions.getItems().addAll(wrap,comments,
            item("在代码实验室运行或调试…",()->owner.app.toLab(owner.lesson.acm(),owner.input)),
            item("导出当前 "+(owner.cpp?".cpp":".java"),()->owner.app.exportSource(editor.getCode())),
            item("在代码中查找",editor::find),
            item("跳到该行下一次执行",()->owner.jumpLine(editor.currentLine())),
            item("跳到下个断点  F9",owner::nextBreakpoint),
            item("清除本课断点",()->editor.setBreakpoints(Set.of())));
        var debug=id(action("break","逐行调试",this::debug,"soft","small"),"debug-source");
        hint(debug,"带上当前输入与断点，以 "+(owner.cpp?"GDB":"JDI")+" 调试完整程序");
        language=id(style(new MenuButton(owner.cpp?"C++":"Java"),"source-language","small"),"source-language");
        language.setFocusTraversable(false);language.setMinWidth(61);language.setAccessibleText("切换代码语言，当前 "+owner.languageName());
        hint(language,"在 Java 21 和 C++20 之间切换，保持当前步骤");
        for(boolean cpp:new boolean[]{false,true}){
            var entry=new RadioMenuItem(cpp?"C++20":"Java 21");
            entry.setSelected(cpp==owner.cpp);
            entry.setOnAction(e->{entry.setSelected(cpp==owner.cpp);owner.app.switchLanguage(cpp);});
            language.getItems().add(entry);
        }
        var bar=style(row(5,language,mode,spacer(),line,debug,actions),"toolstrip");
        bar.widthProperty().addListener((o,a,b)->{
            double w=b.doubleValue();
            debug.setContentDisplay(w<410?ContentDisplay.GRAPHIC_ONLY:ContentDisplay.LEFT);
            show(debug,w>=294);show(line,w>=336);
        });
        var code=new BorderPane(editor);
        code.setTop(bar);code.setMinHeight(100);
        var note=style(new VBox(detail),"row-line","tinted");
        note.setPadding(new Insets(5,10,6,10));detail.setMaxHeight(54);
        code.setBottom(note);
        console.setEditable(false);console.setWrapText(true);
        console.getStyleClass().add("mono");
        inspector.setMinHeight(70);
        stack=tab("调用栈",scroll(calls));
        inspector.getTabs().addAll(tab("变量",scroll(variables)),stack,tab("引用",scroll(refs)),tab("控制台",console));
        inspector.getSelectionModel().selectedIndexProperty().addListener((o,a,b)->refresh());
        split=new SplitPane(code,inspector);
        split.setOrientation(Orientation.VERTICAL);split.setMinSize(0,0);
        split.setDividerPositions(owner.app.position("watch",.68));
        setCenter(split);
        source(mode.getValue().startsWith("ACM"));
    }
    private void debug(){
        if(!owner.ready()||owner.loading)return;
        var marks=editor.breakpoints();
        if(marks.isEmpty()){
            var trace=owner.player.trace();
            for(int i=0;i<trace.size();i++){
                var f=trace.at(i);
                if(f.op()!=Op.START&&f.op()!=Op.OUTPUT&&f.line()>0){marks=Set.of(f.line());break;}
            }
        }
        owner.app.loadLab(owner.lesson.acm(),owner.input+"\n",marks,true);
    }
    void resetLayout(){split.setDividerPositions(.68);}
    void save(){
        if(split.getHeight()>100)owner.app.savePosition("watch",split.getDividerPositions()[0]);
    }
    void source(boolean acm){
        Set<Integer> points=editor.breakpoints();
        if(points.isEmpty()&&editor.getCode().isEmpty()){
            Set<Integer> saved=new HashSet<>();
            for(String value:owner.store.get("breaks",owner.languageKey()).split(","))try{saved.add(Integer.parseInt(value));}catch(NumberFormatException ignored){}
            points=saved;
        }
        String code=acm?owner.lesson.acm():owner.lesson.solution();
        if(comments.isSelected()){
            String[] lines=code.split("\n",-1);
            owner.lesson.notes().forEach((n,text)->{
                if(n>0&&n<=lines.length&&!text.isBlank()&&!lines[n-1].isBlank())
                    lines[n-1]+="  // "+text.replace('\n',' ').replace('\r',' ');
            });
            code=String.join("\n",lines);
        }
        editor.setCode(code);editor.setBreakpoints(points);
        if(owner.ready()) update(owner.player.frame(),null);
    }
    void explain(int n){
        line.setText("L"+n);
        String message=owner.lesson.notes().get(n);
        if(message==null)message=owner.ready()?owner.player.frame().explanation():"单击代码查看逐行讲解，单击行号设置断点。";
        detail.setText(message);
        hint(detail,message);
    }
    void update(Frame f,Frame before){
        current=f;prior=before;
        editor.highlight(f.line());
        explain(f.line());
        stack.setText("调用栈"+(f.stack().isEmpty()?"":" "+f.stack().size()));
        refresh();
    }
    private void refresh(){
        if(current==null)return;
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
            row.set(entry.getKey(),entry.getValue(),before==null?null:before.vars().get(entry.getKey()));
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
        String title=(returned?"已返回   ":"#"+depth+"   ")+c.name()+"("+c.args()+")   ·   L"+c.line();
        var t=new TitledPane();t.setExpanded(false);t.setAnimated(false);t.setText(title);hint(t,title);
        t.setMinWidth(0);t.setMaxWidth(Double.MAX_VALUE);
        t.expandedProperty().addListener((o,a,b)->{
            if(!b){expanded.remove(key);return;}
            if(!returned&&!selected)expanded.add(key);
            if(t.getContent()!=null)return;
            String ls=c.locals().entrySet().stream().map(e->e.getKey()+" = "+e.getValue()).collect(java.util.stream.Collectors.joining("\n"));
            var body=new VBox(4,para("参数   "+(c.args().isBlank()?"无":c.args()),"small"),
                    para(ls.isBlank()?"尚无局部变量":ls,"small","mono","muted"),
                    para(returned?"返回值   "+(c.result().isEmpty()?"空字符串":c.result()):"执行中","small",returned?"green":"dim"));
            var site=btn("查看调用位置  L"+c.line(),()->{owner.pause();editor.highlight(c.line());explain(c.line());},"small","soft");
            hint(site,"查看调用者源码，时间轴保持不动。继续播放后自动跟随。");
            body.getChildren().add(site);t.setContent(body);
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
        console.setText("输入\n"+owner.input+"\n\n"+(f.op()==Op.OUTPUT?"输出\n"+owner.player.trace().result():"当前步骤\n"+f.explanation())+
                "\n\n已记录 "+f.stats().events()+" 次操作 · 比较 "+f.stats().comparisons()+" · 交换 "+f.stats().swaps()+" · 最大深度 "+f.stats().maxDepth());
    }
    private Node empty(String s){return style(para(s,"muted","small"),"row-line");}
    void theme(){editor.setReduced(owner.app.reduced);editor.setLight(owner.app.light);editor.setFontSize(owner.app.fontSize);}
}
