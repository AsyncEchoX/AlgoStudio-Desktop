package cn.algostudio.desktop;

import com.google.gson.JsonElement;
import java.util.*;
import java.util.function.*;
import java.util.stream.IntStream;
import javafx.application.Platform;
import javafx.beans.property.ReadOnlyObjectWrapper;
import javafx.css.PseudoClass;
import javafx.geometry.Pos;
import javafx.scene.control.*;
import javafx.scene.layout.*;
import javafx.scene.text.Font;
import javafx.scene.text.Text;
import static cn.algostudio.desktop.Fx.*;

/** One shared row index and scrollbar keep the submitted and expected values aligned. */
final class SqlResults extends BorderPane {
    private static final PseudoClass ON=PseudoClass.getPseudoClass("chosen");
    private final Button[] samples=new Button[2];
    private final CheckBox differences=id(new CheckBox("只看差异"),"sql-differences");
    private final Label message=id(label("","small","sql-message"),"sql-detail");
    private final Label number=id(label("","dim","mono"),"sql-difference-count");
    private final Label tag=id(label("","small","bold","gold"),"sql-source-tag");
    private final HBox navigator;
    private final MenuButton copyMenu=id(new MenuButton("复制"),"sql-copy-result");
    private final Button enlarge;
    private final IntConsumer choose;
    private final Consumer<String> copy;
    private SqlJudge.Verdict verdict;
    private SqlJudge.Case data;
    private int position;
    private TableView<Integer> results;
    private final List<TableColumn<Integer,Integer>> left=new ArrayList<>(),right=new ArrayList<>();
    private final List<Double> widths=new ArrayList<>();

    SqlResults(IntConsumer choose,Consumer<String> copy,Runnable focus,Runnable hide){
        this.choose=choose;this.copy=copy;
        setId("sql-results");getStyleClass().add("sql-results");setMinSize(0,148);
        for(int i=0;i<samples.length;i++){
            int k=i;
            samples[i]=id(btn("",()->choose.accept(k),"small","sql-sample"),"sql-result-"+(i==0?"a":"b"));
        }
        differences.setOnAction(e->{rows();locate();});
        enlarge=id(btn("放大",focus,"flat","small"),"sql-enlarge");
        var collapse=id(icon("down","收起结果，继续编辑",hide),"sql-collapse");
        var top=style(row(6,samples[0],samples[1],differences,tag,spacer(),copyMenu,enlarge,collapse),"sql-result-tabs");
        mark(false,false);
        var previous=id(icon("prev","上一处差异",()->move(-1)),"sql-diff-prev");
        var next=id(icon("next","下一处差异",()->move(1)),"sql-diff-next");
        navigator=row(3,previous,number,next);
        message.setMaxWidth(Double.MAX_VALUE);HBox.setHgrow(message,Priority.ALWAYS);
        message.setWrapText(true);message.setMaxHeight(52);
        var detail=style(row(6,message,navigator),"sql-result-detail");
        setTop(new VBox(top,detail));
    }
    void enlarged(boolean value){enlarge.setText(value?"返回编辑":"放大");}
    void mark(boolean reference,boolean changed){
        tag.setText(reference?"参考试跑":changed?"上次结果":"");show(tag,reference||changed);
    }
    void setVerdict(SqlJudge.Verdict value){
        verdict=value;
        for(int i=0;i<2;i++){
            var c=value.cases().get(i);
            samples[i].setText("样例 "+(i==0?"A":"B")+"  "+c.status());
            samples[i].getStyleClass().removeAll("sql-ok","sql-bad");
            samples[i].getStyleClass().add(c.passed()?"sql-ok":"sql-bad");
            hint(samples[i],c.detail(0));
        }
        sample(value.firstFailure());
    }
    void sample(int n){
        if(verdict==null)return;
        position=0;
        data=verdict.cases().get(n);
        for(int i=0;i<2;i++)samples[i].pseudoClassStateChanged(ON,n==i);
        differences.setSelected(false);
        differences.setDisable(data.differences().isEmpty());
        show(navigator,!data.differences().isEmpty());
        copyMenu.getItems().clear();
        if(data.actual()!=null)copyMenu.getItems().add(item("复制实际结果",()->copy.accept(data.actual().tsv())));
        copyMenu.getItems().add(item("复制预期结果",()->copy.accept(data.expected().tsv())));
        copyMenu.getItems().add(item("复制判题说明",()->copy.accept(message.getText())));
        buildTable();rows();locate();
    }
    void clear(){
        verdict=null;data=null;results=null;
        left.clear();right.clear();widths.clear();setCenter(null);
    }
    private void move(int step){
        position=Math.floorMod(position+step,data.differences().size());locate();
    }
    private void locate(){
        var details=data.differences();
        String explanation=data.detail(position);
        if(!details.isEmpty()&&details.get(position).row()!=Math.min(data.actual().height(),data.expected().height())){
            int missing=data.expected().height()-data.actual().height();
            if(missing!=0)explanation=(missing>0?"少 ":"多 ")+Math.abs(missing)+" 行  ·  "+explanation;
        }
        message.setText(explanation);hint(message,explanation);
        message.getStyleClass().removeAll("red","green");
        message.getStyleClass().add(data.passed()?"green":"red");
        number.setText(details.isEmpty()?"":(position+1)+" / "+details.size());
        results.refresh();
        if(details.isEmpty())return;
        var chosen=details.get(position);
        var table=results;
        Platform.runLater(()->{
            if(table!=results||table.getScene()==null)return;
            int i=table.getItems().indexOf(chosen.row());
            if(i>=0)table.scrollTo(Math.max(0,i-1));
            if(chosen.col()>=0&&chosen.col()<left.size())table.scrollToColumn(left.get(chosen.col()));
        });
    }
    private void rows(){
        int n=Math.max(data.expected().height(),data.actual()==null?0:data.actual().height());
        int m=Math.max(data.expected().width(),data.actual()==null?0:data.actual().width());
        results.getItems().setAll(IntStream.range(0,n).filter(r->!differences.isSelected()
                ||IntStream.range(0,m).anyMatch(c->data.different(r,c))).boxed().toList());
    }
    private void buildTable(){
        left.clear();right.clear();widths.clear();
        results=id(new TableView<>(),"sql-diff-table");
        results.getStyleClass().add("sql-compare");
        results.setMinSize(0,0);results.setFixedCellSize(28);
        results.setColumnResizePolicy(TableView.UNCONSTRAINED_RESIZE_POLICY);
        var actual=data.actual();var expected=data.expected();
        var counter=column("#");
        counter.setMinWidth(37);counter.setMaxWidth(37);counter.setPrefWidth(37);
        counter.setCellFactory(col->new TableCell<>(){
            @Override protected void updateItem(Integer value,boolean empty){
                super.updateItem(value,empty);setText(empty||value==null?"":Integer.toString(value+1));
            }
        });
        counter.getStyleClass().add("sql-number-column");
        results.getColumns().add(counter);
        int count=Math.max(actual==null?0:actual.width(),expected.width());
        var measure=new Text();measure.setFont(Font.font("Microsoft YaHei UI",12));
        for(int c=0;c<count;c++){
            double fit=width(measure,expected,c);
            if(actual!=null)fit=Math.max(fit,width(measure,actual,c));
            widths.add(Math.max(64,Math.min(185,fit)));
        }
        if(actual!=null)addGroup(actual,true,count);
        addGroup(expected,false,count);
        var table=results;
        table.widthProperty().addListener((o,b,w)->{if(results==table)sizeColumns(w.doubleValue());});
        setCenter(table);
        sizeColumns(getWidth());
        Platform.runLater(()->{
            if(table==results&&table.getScene()!=null)
                for(var header:table.lookupAll(".column-header .label"))
                    if(header instanceof Label label&&label.getText()!=null)hint(label,label.getText());
        });
    }
    private double width(Text measure,SqlJudge.Table t,int col){
        if(col>=t.width())return 0;
        measure.setText(t.cols().get(col));double w=measure.getLayoutBounds().getWidth()+28;
        for(int i=0;i<t.height();i++){
            String shown=SqlJudge.display(t.value(i,col));
            measure.setText(shown.substring(0,Math.min(38,shown.length())));
            w=Math.max(w,measure.getLayoutBounds().getWidth()+19);
            if(w>184)break;
        }
        return w;
    }
    private void sizeColumns(double width){
        double available=(width-55)/(left.isEmpty()?1:2);
        double total=widths.stream().mapToDouble(Double::doubleValue).sum();
        double extra=Math.max(0,available-total)/widths.size();
        double ratio=total>available?Math.max(.72,available/total):1;
        for(int i=0;i<widths.size();i++){
            double w=Math.floor(Math.max(53,widths.get(i)*ratio+extra));
            if(!left.isEmpty())left.get(i).setPrefWidth(w);
            right.get(i).setPrefWidth(w);
        }
    }
    private TableColumn<Integer,Integer> column(String text){
        var column=new TableColumn<Integer,Integer>(text);
        column.setCellValueFactory(cell->new ReadOnlyObjectWrapper<>(cell.getValue()));
        column.setSortable(false);column.setReorderable(false);
        return column;
    }
    private void addGroup(SqlJudge.Table t,boolean actual,int count){
        var key=actual?"实际结果":"预期结果";
        var group=column(key+"   "+t.height()+" 行 · "+t.width()+" 列");
        var list=actual?left:right;
        for(int i=0;i<count;i++){
            int col=i;
            var header=column(col<t.width()?t.cols().get(col):"缺列");
            header.setMinWidth(48);
            if(!actual&&col==0&&data.actual()!=null)header.getStyleClass().add("sql-start");
            header.setCellFactory(c->new ValueCell(t,actual,col));
            group.getColumns().add(header);list.add(header);
        }
        results.getColumns().add(group);
    }
    private final class ValueCell extends TableCell<Integer,Integer> {
        final SqlJudge.Table table;
        final boolean actual;
        final int col;
        final Label value=label("","small");
        ValueCell(SqlJudge.Table table,boolean actual,int col){
            this.table=table;this.actual=actual;this.col=col;
            setAlignment(Pos.CENTER_LEFT);value.setMaxWidth(Double.MAX_VALUE);
        }
        @Override protected void updateItem(Integer row,boolean empty){
            super.updateItem(row,empty);
            getStyleClass().removeAll("sql-wrong","sql-target","sql-focus");
            value.getStyleClass().removeAll("red","green","gold","muted","bold");
            if(empty||row==null||data==null){setGraphic(null);setAccessibleText(null);return;}
            JsonElement cell=table.value(row,col);
            boolean differs=data.different(row,col);
            if(differs){
                getStyleClass().add(actual?"sql-wrong":"sql-target");
                value.getStyleClass().addAll(actual?"red":"green","bold");
                if(!data.differences().isEmpty()){
                    var d=data.differences().get(position);
                    if((d.row()==-1||row==d.row())&&d.col()==col)getStyleClass().add("sql-focus");
                }
            }else if(cell==null||cell.isJsonNull())value.getStyleClass().add("gold");
            String shown=SqlJudge.display(cell);
            if(cell!=null&&!cell.isJsonNull()&&cell.getAsJsonPrimitive().isString()
                    &&(shown.isBlank()||shown.equalsIgnoreCase("NULL")||shown.equals("—")||shown.matches("[+-]?\\d+(\\.\\d+)?")))
                shown=SqlJudge.readable(cell);
            value.setText(shown.replace("\n","↵").replace("\r","").replace("\t","⇥"));
            String name=col<table.width()?table.cols().get(col):"缺列";
            String help=(actual?"实际":"预期")+"  第 "+(row+1)+" 行第 "+(col+1)+" 列（"+name+"）  "+SqlJudge.readable(cell);
            hint(value,help);setAccessibleText(help);setGraphic(value);
        }
    }
}
