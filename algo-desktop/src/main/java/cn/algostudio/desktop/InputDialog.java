package cn.algostudio.desktop;

import cn.algostudio.core.*;
import javafx.geometry.Insets;
import javafx.scene.control.*;
import javafx.scene.layout.*;
import javafx.stage.Window;
import java.util.*;
import static cn.algostudio.desktop.Fx.*;

final class InputDialog {
    private InputDialog(){}
    static Optional<String> edit(Window owner,Lesson l,String input){
        var d=new Dialog<String>();
        dialog(d,owner,"输入数据");
        d.setHeaderText(l.name()+"   ·   自定义输入");
        var accept=new ButtonType("执行并生成动画",ButtonBar.ButtonData.OK_DONE);
        d.getDialogPane().getButtonTypes().setAll(accept,new ButtonType("取消",ButtonBar.ButtonData.CANCEL_CLOSE));
        var area=style(new TextArea(input),"mono");
        area.setPrefRowCount(5);area.setPrefColumnCount(45);area.setWrapText(true);
        var expected=para("","small","muted");
        var samples=new FlowPane(6,4);
        int i=0;
        for(Example ex:l.examples()){
            var b=btn("示例 "+(++i),()->{area.setText(ex.input());expected.setText("预期结果    "+shortText(ex.expected()));},"small");
            hint(b,ex.input()+"\n→ "+shortText(ex.expected()));
            samples.getChildren().add(b);
        }
        area.textProperty().addListener((o,a,b)->expected.setText(""));
        samples.getChildren().addAll(action("shuffle","随机",()->area.setText(cn.algostudio.library.RandomInputs.generate(l.id(),java.util.concurrent.ThreadLocalRandom.current())),"soft","small"),
            btn("清空",()->{area.clear();area.requestFocus();},"flat","small"));
        var v=new VBox(12,para(l.format(),"prose"),samples,area,expected,para("数组可以用空格、逗号或方括号。请按说明分行，空数组填 []，空字符串填 \"\"。","muted","small"));
        v.setPadding(new Insets(4,6,0,6));v.setPrefWidth(465);d.getDialogPane().setContent(v);
        d.setResultConverter(b->b==accept?area.getText():null);
        d.setOnShown(e->area.requestFocus());
        return d.showAndWait();
    }
    private static String shortText(String s){return s.length()>140?s.substring(0,140)+"…":s;}
}
