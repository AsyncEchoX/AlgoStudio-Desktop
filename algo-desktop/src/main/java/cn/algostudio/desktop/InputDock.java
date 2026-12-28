package cn.algostudio.desktop;

import cn.algostudio.library.RandomInputs;
import javafx.geometry.Pos;
import javafx.scene.control.*;
import javafx.scene.layout.*;
import java.util.*;
import java.util.concurrent.ThreadLocalRandom;
import java.util.regex.Pattern;
import static cn.algostudio.desktop.Fx.*;

/** Input is plain text in the exact same format as the exported program.
 * Each new structural command extends the replayable script; undo deletes one command. */
final class InputDock extends HBox {
    private record Operation(String title,String command,String prompt){
        @Override public String toString(){return title;}
        boolean values(){return !prompt.isBlank();}
    }
    private final StudyView owner;
    private final String id;
    final TextField data=id(style(new TextField(),"small","mono"),"quick-input");
    final TextField other=id(style(new TextField(),"small","mono"),"quick-second");
    final Button run;
    final ComboBox<Operation> action;
    final Button undo;
    private final boolean editor,heap;
    private final String second;
    private final boolean commands;
    private final boolean twoRows;
    private final String delimiter;
    private final Label info=label("","dim");
    private String encoded="";
    private String loaded="";
    private static Operation op(String title,String cmd,String prompt){return new Operation(title,cmd,prompt);}
    private static final Operation BUILD=op("重建","build","输入初始数组，空表填 -");
    private static final Operation HASH=op("重建","build","键 值  键 值");
    private static final Operation HEAP_MIN=op("建小堆","build","初始数组");
    private static final Operation HEAP_MAX=op("建大堆","build","初始数组");
    private static final Operation SEARCH=op("查找","find","值");
    private static final Operation DELETE=op("删除","remove","下标");
    private static final Operation POP=op("弹出","pop","");
    private static final Operation TOP=op("栈顶","top","");
    private static final Operation ADD=op("压入","push","值");
    private static List<Operation> ops(String id){
        return switch(id){
            case "list-editor","double-editor","ring-editor","array-editor" -> List.of(BUILD,
                op("头插","head","值"),op("尾插","tail","值"),op("插入","insert","位置 值"),DELETE,SEARCH,op("反转","reverse",""));
            case "hash-editor" -> List.of(HASH,op("写入","put","键 值"),op("查询","get","键"),op("删除","remove","键"));
            case "heap-ops" -> List.of(HEAP_MIN,HEAP_MAX,op("入堆","push","值"),op("堆顶","top",""),op("取出","pop",""),op("排空","drain",""));
            case "stack-editor" -> List.of(BUILD,ADD,POP,TOP);
            case "queue-editor" -> List.of(BUILD,op("入队","offer","值"),op("出队","poll",""),op("队首","peek",""));
            case "deque-editor" -> List.of(BUILD,op("头部加","first","值"),op("尾部加","last","值"),
                op("头部删","popfirst",""),op("尾部删","poplast",""),op("读头","front",""),op("读尾","back",""));
            case "bst","avl","red-black" -> List.of(op("插入","1","键"),op("查找","0","键"),op("删除","-1","键"));
            case "trie" -> List.of(op("插入","+","单词"),op("查询","?","单词"),op("前缀","^","前缀"));
            case "min-stack" -> List.of(ADD,POP,TOP,op("最小值","min",""));
            case "fenwick","segment-tree" -> List.of(op("区间和","0","左 右"),op("修改","1","下标 新值"));
            case "lru" -> List.of(op("写入","1","键 值"),op("读取","0","键"));
            case "compression" -> List.of(op("查根","","下标"));
            case "union-find" -> List.of(op("合并","","顶点 顶点"));
            default -> List.of();
        };
    }

    InputDock(StudyView owner){
        super(5);this.owner=owner;id=owner.lesson.id();setAlignment(Pos.CENTER_LEFT);
        style(this,"input-dock");setMinWidth(0);
        data.setMinWidth(48);data.setMaxWidth(Double.MAX_VALUE);HBox.setHgrow(data,Priority.ALWAYS);
        other.setMinWidth(40);other.setPrefWidth(61);other.setMaxWidth(94);
        data.setOnAction(e->submit());other.setOnAction(e->submit());
        var actions=ops(id);
        heap="heap-ops".equals(id);editor=heap||id.endsWith("-editor");
        commands=!actions.isEmpty();twoRows=Set.of("segment-tree","fenwick","lru","compression","union-find").contains(id);
        delimiter=editor?"\n":Set.of("min-stack","trie","compression").contains(id)?" ":";";
        second=switch(id){
            case "binary","lower","upper","linear","rotated","range-search","two-sum","subarray-k","min-subarray" -> "目标";
            case "combine","rotate","kth-largest-heap","kth-largest","window-max","window-slow","fixed-window","top-frequency","reverse-k" -> "k";
            default -> "";
        };
        run=id(btn(commands?"执行":"运行",this::submit,"soft","small","bold"),"quick-run");
        var random=id(icon("shuffle","随机生成一组合法输入并重新执行",this::random),"random");
        var clear=id(icon("erase",editor?"清空结构":commands?"清空操作":"清空输入框",this::clear),"clear");
        undo=id(icon("reset","撤销最后一个操作并重新计算",this::undo),"undo-command");
        action=style(new ComboBox<>(),"small");
        action.setId("operation");action.setMinWidth(80);action.setPrefWidth(95);action.setFocusTraversable(false);
        info.setMaxWidth(Double.MAX_VALUE);
        if(commands){
            action.getItems().addAll(actions);
            action.valueProperty().addListener((o,old,now)->configure());
            getChildren().addAll(action,data,info,run,undo,random,clear);
            action.getSelectionModel().selectFirst();
            hint(action,"选择一项操作。新操作接在已有指令之后，保留完整时间轴。");
        }else{
            data.setPromptText("输入数据");
            hint(data,owner.lesson.format()+"\n多行用 ｜ 分开，或点上方“输入数据”逐行编辑。");
            getChildren().add(data);
            if(!second.isBlank()){
                var label=label(second,"muted","small");label.setMinWidth(USE_PREF_SIZE);
                other.setPromptText(second);hint(other,second+" · "+owner.lesson.format());
                getChildren().addAll(label,other);
            }
            getChildren().addAll(run,random,clear);
        }
        widthProperty().addListener((o,old,value)->{
            double w=value.doubleValue();
            show(random,w>(commands?378:353));
            action.setPrefWidth(w<410?81:96);other.setPrefWidth(w<375?44:68);
            if(commands)updateInfo(w);
        });
        setInitial(owner.input);
    }
    private boolean building(){return action.getValue()!=null&&action.getValue().command().equals("build");}
    private String build(String value){
        if(heap)return (value.isEmpty()?"[]":value)+"\n"+(action.getValue()==HEAP_MAX?"max":"min")+"\nbuild";
        return value.isEmpty()?"-":value;
    }
    private void configure(){
        Operation choice=action.getValue();if(choice==null)return;
        data.setText(building()?initial(owner.input):"");
        data.setPromptText(choice.prompt());
        hint(data,building()?"替换初始数组并移除旧操作":choice.prompt()+" · "+owner.lesson.format());
        hint(run,building()?"使用新数据建立结构":"接在现有操作之后，仅播放新增步骤");
        show(data,choice.values());updateInfo(getWidth());
    }
    private void updateInfo(double width){
        if(!commands||action.getValue()==null)return;
        boolean arg=action.getValue().values();
        show(info,!arg||width>555);
        info.setMinWidth(arg?0:36);
        HBox.setHgrow(info,arg?Priority.NEVER:Priority.ALWAYS);
        info.setMaxWidth(arg?USE_PREF_SIZE:Double.MAX_VALUE);
    }
    void setInitial(String text){
        loaded=text;
        if(commands){
            if(building()){
                if(heap)action.setValue(text.lines().skip(1).findFirst().orElse("min").strip().equals("max")?HEAP_MAX:HEAP_MIN);
                data.setText(initial(text));
            }else data.clear();
            int count=script(text).size();
            info.setText(count+" 条");
            hint(info,"已录入 "+count+" 条操作，接续时从最后一条命令的结果开始。");
            undo.setDisable(count==0);
        }else if(!second.isBlank()){
            int split=text.indexOf('\n');
            data.setText(split<0?text:text.substring(0,split));
            other.setText(split<0?"":text.substring(split+1).strip());
        }else{
            encoded=text.replace("\n"," ｜ ");data.setText(encoded);
        }
        data.home();other.home();
    }
    boolean active(){return data.isFocused()||other.isFocused();}
    /** Unsubmitted edits belong to the shared input, independently of the last verified trace. */
    record Draft(int operation,String data,String other){}
    Draft draft(){return new Draft(action.getSelectionModel().getSelectedIndex(),data.getText(),other.getText());}
    void restore(Draft draft){
        if(commands&&draft.operation()>=0)action.getSelectionModel().select(draft.operation());
        data.setText(draft.data());other.setText(draft.other());
    }
    private String initial(String s){return s.split("\n",-1)[0];}
    private List<String> script(String s){
        if(editor){
            var steps=new ArrayList<>(s.lines().skip(heap?2:1).map(String::strip).filter(x->!x.isEmpty()).toList());
            // A two-line heap input implicitly drains the heap. Preserve that effect when appending.
            if(heap&&steps.isEmpty())steps.add("drain");
            if(heap)steps.removeIf("build"::equals);
            return steps;
        }
        String body=twoRows?s.substring(Math.max(0,s.indexOf('\n')+1)):s;
        if(body.equals("[]")||body.isBlank())return new ArrayList<>();
        if(delimiter.equals(";"))body=body.replaceAll("\\]\\s*[,，]\\s*\\[",";").replace('；',';');
        else body=body.replaceAll("[,，]"," ");
        return new ArrayList<>(Arrays.stream(body.replace("[","").replace("]","").strip().split(delimiter.equals(" ")?"\\s+":Pattern.quote(delimiter)))
                .map(String::strip).filter(x->!x.isBlank()).toList());
    }
    private String assemble(List<String> commands){
        String appended=String.join(delimiter,commands);
        if(heap)return initial(owner.input)+"\n"+owner.input.lines().skip(1).findFirst().orElse("min")+"\n"+(commands.isEmpty()?"build":appended);
        if(editor)return initial(owner.input)+(commands.isEmpty()?"":"\n"+appended);
        return (twoRows?initial(owner.input)+"\n":"")+(commands.isEmpty()?"[]":appended);
    }
    void random(){
        if(owner.loading)return;
        String proposed=RandomInputs.generate(id,ThreadLocalRandom.current());
        if(editor){
            action.getSelectionModel().select(heap&&proposed.lines().skip(1).findFirst().orElse("").equals("max")?1:0);
            proposed=build(initial(proposed));
        }
        owner.runInput(proposed,true,false);
    }
    void clear(){
        owner.pause();
        if(commands){
            if(editor){
                action.getSelectionModel().select(heap&&owner.input.lines().skip(1).findFirst().orElse("").equals("max")?1:0);
                owner.runInput(build(""));
            }
            else owner.runInput(assemble(List.of()));
        }else{data.clear();other.clear();data.requestFocus();}
    }
    void undo(){
        if(owner.loading)return;
        var list=script(owner.input);if(list.isEmpty())return;
        list.removeLast();
        owner.runInput(assemble(list),false,true);
    }
    String proposed(){
        if(commands)return owner.input;
        if(!second.isBlank())return data.getText()+"\n"+other.getText();
        if(data.getText().equals(encoded))return loaded;
        String separator=owner.lesson.examples().getFirst().input().contains("\n")?"[|｜]":"｜";
        return data.getText().replaceAll(" *"+separator+" *","\n");
    }
    void submit(){
        if(owner.loading)return;
        if(!commands){owner.runInput(proposed(),true,false);return;}
        var choice=action.getValue();String value=data.getText().strip();
        if(building()){owner.runInput(build(value),true,false);return;}
        if(choice.values()&&value.isEmpty()){
            owner.app.toast("请先输入"+choice.prompt());data.requestFocus();return;
        }
        String cmd=choice.command();
        if(choice.values()){
            if(id.equals("trie"))cmd+=value;
            else if(id.equals("min-stack")||cmd.isBlank())cmd=value;
            else cmd+=" "+value+(id.equals("lru")&&cmd.equals("0")?" 0":"");
        }
        var list=script(owner.input);list.add(cmd);
        owner.runInput(assemble(list),true,true);
    }
}
