package cn.algostudio.desktop;

import cn.algostudio.library.*;
import javafx.scene.control.*;
import javafx.scene.input.Clipboard;
import javafx.scene.input.ClipboardContent;
import javafx.scene.layout.*;
import java.util.function.Consumer;

import static cn.algostudio.desktop.Fx.*;

/** The reading tab and the blank editor share the same statement, examples and copy actions. */
final class QuestionPane {
    private QuestionPane() {}

    static VBox create(StudyView study, boolean practice) {
        return create(study,practice,value->{
            var data=new ClipboardContent();
            data.putString(value);
            study.app.toast(Clipboard.getSystemClipboard().setContent(data)?"已复制到剪贴板":"未能访问剪贴板");
        });
    }

    static VBox create(StudyView study, boolean practice, Consumer<String> copy) {
        var l=study.lesson;
        var q=Question.of(l.id());
        var f=CodeTopFrequency.of(l.id());
        var v=style(new VBox(9),"reading");
        var title=id(para(q.title(),"subtitle"),"question-title");
        var difficulty=label(q.difficulty(),"bold",switch(q.difficulty()){
            case "简单" -> "green"; case "中等" -> "gold"; default -> "red";
        });
        var link=id(study.app.problem(l),practice?"leetcode-practice":"leetcode-question");
        link.setMinWidth(0);
        var all=id(btn("复制题目",()->copy.accept(q.text(l)),"soft","small"),"copy-question");
        all.setMinWidth(Region.USE_PREF_SIZE);
        hint(all,"复制题意、范围、全部样例、出现次数和力扣链接");
        var badge=id(label(f.heading(),"ct-badge"),"question-frequency");
        if(f.kind()!=CodeTopFrequency.Kind.TOP)badge.getStyleClass().add(f.direct()?"outside":"reference");
        hint(badge,f.description());
        v.getChildren().addAll(title,row(6,difficulty,link,spacer(),all),
            row(6,badge,label(CodeTop.DATE+" 快照","dim","small")));
        if(!f.direct()||!f.sourceTitle().replace(" ","").equals(q.title().replace(" ","")))
            v.getChildren().add(para(f.detail(),"small","muted"));
        v.getChildren().addAll(id(para(q.body(),"prose"),"question-body"),
            label("输入与输出","section","green"),para(l.format(),"prose"),
            label("数据范围与约定","section","green"),id(para(q.constraints(),"prose"),"question-limits"));
        Tutorial.of(l.id()).ifPresent(article->{
            var read=study.app.tutorial(article,practice?"tutorial-practice":"tutorial-question");
            var name=para(article.title(),"small","muted");
            HBox.setHgrow(name,Priority.ALWAYS);
            v.getChildren().add(row(6,read,name));
        });
        if (!practice) q.companionSql().ifPresent(sql->{
            var duplicate=id(btn("复制 SQL",()->copy.accept(sql),"soft","small"),"copy-sql");
            var panel=id(new TitledPane("SQL 参考解法",new VBox(7,
                id(para(q.sqlNotice().orElse("语句经 SQLite 验证。请用临时练习表运行。"),"muted","small"),
                    "reference-sql-note"),
                id(para(sql,"snippet"),"reference-sql"),duplicate)),"reference-sql-panel");
            panel.setExpanded(false);
            panel.setAnimated(false);
            v.getChildren().add(panel);
        });
        if(practice){
            var hint=new TitledPane("需要提示时展开",para(l.invariant(),"prose"));
            hint.setExpanded(false);hint.setAnimated(false);
            String task=switch(study.language){
                case JAVA->"编写包含 Main 类的完整程序。";
                case CPP->"编写包含 main() 的完整程序。";
                case PYTHON->"编写完整的 Python 脚本，从标准输入读取数据，用 print 输出答案。";
            };
            v.getChildren().addAll(hint,para(task+"每组数据使用全新进程，按示例格式比较结果。","muted","small"));
        }
        int n=0;
        for(var ex:l.examples()){
            var input=Question.show(ex.input());
            var output=Question.show(ex.expected());
            var actions=row(4,label("示例 "+(++n),"section","green"),spacer(),
                    id(btn("复制输入",()->copy.accept(input),"flat","small"),"copy-input-"+n));
            if(!practice)actions.getChildren().add(id(btn("演示此例",()->study.runFromStart(ex.input()),"soft","small"),"show-case-"+n));
            var sample=para("输入\n"+input+"\n输出\n"+output,"snippet");
            v.getChildren().addAll(actions,sample);
            if(n==1)v.getChildren().add(id(para(q.exampleNote(),"prose"),"question-example"));
        }
        // Keep the original, searchable course scenario available to a learner
        // who found this task by its narrative rather than by its title.
        if(practice&&!q.body().equals(l.scenario()))
            v.getChildren().addAll(label("练习场景","section","green"),para(l.scenario(),"prose"));
        return v;
    }
}
