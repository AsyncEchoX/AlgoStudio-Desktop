package cn.algostudio.desktop;

import javafx.beans.property.ReadOnlyStringWrapper;
import javafx.geometry.Pos;
import javafx.scene.control.*;
import javafx.scene.layout.*;
import javafx.scene.text.Font;
import javafx.scene.text.Text;
import java.util.*;
import java.util.function.Consumer;
import static cn.algostudio.desktop.Fx.*;

/** Short state histories wrap, while relational data keeps the original column and row order. */
final class InterviewTables {
    private InterviewTables(){}
    static Region view(InterviewLesson.Grid data,boolean history,Consumer<String> copy) {
        var name=label(data.name(),"bold");
        var title=row(7,name,label(data.rows().size()+" 行","small","dim"),spacer(),
                btn("复制表格",()->copy.accept(data.tsv()),"small","flat"));
        var box=new VBox(5,title,history?history(data):table(data));box.setMinWidth(0);
        hint(name,data.name());
        return box;
    }
    private static GridPane history(InterviewLesson.Grid data){
        var pane=style(new GridPane(),"interview-history");
        for(double width:List.of(34.,66.)){
            var column=new ColumnConstraints();column.setPercentWidth(width);pane.getColumnConstraints().add(column);
        }
        for(int r=0;r<data.rows().size();r++){
            var pair=data.rows().get(r);
            for(int col=0;col<2;col++){
                var text=para(pair.get(col),"small",col==0?"bold":"muted");
                var cell=style(new StackPane(text),"history-cell");
                if(r==data.rows().size()-1)cell.getStyleClass().add("history-current");
                cell.setMinWidth(0);cell.setAlignment(Pos.CENTER_LEFT);
                pane.add(cell,col,r);
            }
        }
        return pane;
    }
    private static TableView<List<String>> table(InterviewLesson.Grid data){
        var t=style(new TableView<List<String>>(),"interview-grid");
        t.setMinWidth(0);t.setColumnResizePolicy(TableView.UNCONSTRAINED_RESIZE_POLICY);
        t.setFixedCellSize(29);
        t.setPrefHeight(Math.min(398,29*data.rows().size()+56));
        t.setMinHeight(Region.USE_PREF_SIZE);
        t.getItems().setAll(data.rows());
        var measure=new Text();measure.setFont(Font.font("Microsoft YaHei UI",12));
        double[] minimum=new double[data.columns().size()];
        for(int i=0;i<data.columns().size();i++){
            int c=i;
            String header=data.columns().get(c);
            var column=new TableColumn<List<String>,String>(header);
            column.setReorderable(false);column.setSortable(false);
            column.setCellValueFactory(value->new ReadOnlyStringWrapper(value.getValue().get(c)));
            measure.setText(header);
            double width=measure.getLayoutBounds().getWidth()+31;
            for(var row:data.rows()){
                measure.setText(row.get(c));
                width=Math.max(width,measure.getLayoutBounds().getWidth()+21);
            }
            minimum[i]=Math.max(64,Math.ceil(width));column.setPrefWidth(minimum[i]);
            column.setCellFactory(ignored->new TableCell<>() {
                private final Label field=label("","small");
                @Override protected void updateItem(String value,boolean empty){
                    super.updateItem(value,empty);
                    if(empty||value==null){setGraphic(null);setAccessibleText(null);return;}
                    field.setText(value);
                    if("NULL".equals(value)&&!field.getStyleClass().contains("gold"))field.getStyleClass().add("gold");
                    else if(!"NULL".equals(value))field.getStyleClass().remove("gold");
                    hint(field,header+" · "+value);setGraphic(field);setAccessibleText(header+" "+value);
                }
            });
            t.getColumns().add(column);
        }
        double sum=Arrays.stream(minimum).sum();
        t.widthProperty().addListener((obs,a,b)->{
            double extra=Math.max(0,b.doubleValue()-sum-17)/minimum.length;
            for(int i=0;i<minimum.length;i++)t.getColumns().get(i).setPrefWidth(minimum[i]+extra);
        });
        return t;
    }
}
