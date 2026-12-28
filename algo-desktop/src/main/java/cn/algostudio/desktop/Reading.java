package cn.algostudio.desktop;

import cn.algostudio.core.*;
import cn.algostudio.library.CodeTop;
import cn.algostudio.library.CodeTopFrequency;
import cn.algostudio.library.Tutorial;
import cn.algostudio.storage.*;
import javafx.geometry.Insets;
import javafx.scene.Node;
import javafx.scene.control.*;
import javafx.scene.layout.*;
import java.time.LocalDate;
import java.util.*;
import static cn.algostudio.desktop.Fx.*;

/** Per-lesson reading, line commentary, practice bookkeeping and notes. */
final class Reading {
    private final StudyView owner;
    private final Lesson lesson;
    private final Store store;
    Reading(StudyView owner){this.owner=owner;lesson=owner.lesson;store=owner.store;}
    Node guide(){
        var v=style(new VBox(10),"reading");
        var link=owner.app.problem(lesson);
        link.setId("leetcode-reading");
        var title=para(lesson.name(),"subtitle");
        HBox.setHgrow(title,Priority.ALWAYS);title.setMinWidth(0);
        v.getChildren().addAll(row(8,title,spacer(),link),para(lesson.scenario(),"prose"),
                para("输入与输出  ·  "+lesson.format(),"muted","prose"));
        Tutorial.of(lesson.id()).ifPresent(article->v.getChildren().add(row(6,
                owner.app.tutorial(article,"tutorial-reading"),para(article.title(),"small","muted"))));
        CodeTop.forProblem(lesson.id()).ifPresentOrElse(item->{
            var badge=label(item.heading(),"ct-badge");
            badge.setId("codetop-guide");
            v.getChildren().addAll(badge,para(item.category()+"   ·   "+item.level()+"   ·   "+CodeTop.DATE+" 频度快照","muted","small"));
            var method=para((item.preferred(lesson.id())?"最优解 · ":"当前解法 · ")+item.nameOf(lesson.id()),"section","green");
            method.setId("method-name");
            v.getChildren().add(method);
            var reason=para(item.rationale(),"prose");
            reason.setId("method-reason");
            v.getChildren().addAll(para("为什么首选"+item.method(),"bold"),reason,
                    para("在本题约束和所列解法中，先比较运行时间，再考虑辅助空间。并列时推荐其中一种。","muted","small"));
            for(var choice:item.methods()){
                var other=owner.app.course(choice.id());
                boolean self=choice.id().equals(lesson.id());
                var choose=btn(self?"当前":"演示",()->owner.switchMethod(choice.id()),"flat","small","problem");
                choose.setId("guide-"+choice.id());choose.setDisable(self);
                choose.setMinWidth(Region.USE_PREF_SIZE);
                var titleLine=para((item.preferred(choice.id())?"最优解 · ":"")+choice.name(),"bold",self?"green":"prose");
                HBox.setHgrow(titleLine,Priority.ALWAYS);titleLine.setMinWidth(0);
                var info=para(other.time().split("。",2)[0]+"   ·   "+other.space().split("。",2)[0],"muted","small");
                v.getChildren().add(style(new VBox(4,row(6,titleLine,choose),info),"row-line"));
            }
        },()->{
            var count=CodeTopFrequency.of(lesson.id());
            var badge=id(label(count.heading(),"ct-badge",count.direct()?"outside":"reference"),"codetop-guide");
            v.getChildren().addAll(badge,para(count.detail()+" · "+CodeTop.DATE+" 快照","muted","small"));
        });
        section(v,"先备知识",lesson.prerequisite());
        section(v,lesson.id().equals("rob")?"动态规划五步法":"解题思路",lesson.principle());
        section(v,"为什么成立",lesson.proof());
        section(v,"变量与含义",lesson.variables());
        section(v,"不变量与递归定义",lesson.invariant());
        section(v,"时间复杂度",lesson.time());
        section(v,"空间复杂度",lesson.space());
        section(v,"边界情况",lesson.boundary());
        section(v,"常见误区",lesson.mistakes());
        section(v,"面试时怎么说",lesson.pitch());
        v.getChildren().addAll(label(owner.languageName()+" 默写模板","section","green"),para(lesson.template(),"snippet"));
        var examples=label("试一组数据","section");
        v.getChildren().add(examples);
        int i=0;
        for(Example ex:lesson.examples()){
            var input=para(ex.input()+"  →  "+ex.expected(),"small","mono");HBox.setHgrow(input,Priority.ALWAYS);
            var b=btn("演示 "+(++i),()->owner.runInput(ex.input()),"flat","small");
            v.getChildren().add(style(row(8,b,input),"row-line"));
        }
        return scroll(v);
    }
    private static void section(VBox v,String title,String text){
        var heading=label(title,"bold","green");VBox.setMargin(heading,new Insets(7,0,0,0));
        v.getChildren().addAll(heading,para(text,"prose"));
    }
    Node lines(){
        var v=style(new VBox(9),"reading");
        v.getChildren().addAll(label("逐行讲解","subtitle"),
            para("点击行号可跳到这行对应的下一次操作。没有执行事件的行会显示代码说明。","muted","small"));
        String[] lines=lesson.solution().split("\n");
        for(int i=0;i<lines.length;i++){
            int n=i+1;
            String text=lines[i].strip();
            if(text.isBlank()||text.matches("[}]+[;]?"))continue;
            var b=btn("L"+n,()->owner.jumpLine(n),"flat","small","mono");
            b.setMinWidth(44);
            var box=new VBox(4,para(text,"mono","blue","small"));
            if(lesson.notes().containsKey(n))box.getChildren().add(para(lesson.notes().get(n),"prose"));
            HBox.setHgrow(box,Priority.ALWAYS);
            var item=style(row(7,b,box),"row-line");
            v.getChildren().add(item);
        }
        return scroll(v);
    }
    Node personal(){
        String id=lesson.id();
        var v=style(new VBox(12),"reading");
        var level=combo(Store.LEVELS,Store.LEVELS.get(store.mastery(id)),s->{
            store.put("mastery",id,Store.LEVELS.indexOf(s));owner.app.sidebar.refresh();
        });
        v.getChildren().add(row(8,label("掌握程度","section"),spacer(),level));
        var counter=label("学习 "+store.number("time",id,0)/60+" 分钟    独立完成 "+store.number("solved",id,0)+" 次    错误 "+store.number("miss",id,0)+" 次","muted","small");
        var attempts=new StringJoiner("    ");
        for(var language:Language.values()){
            attempts.add(language.label()+" "+store.number("solvedByLanguage",id+language.suffix(),0)+" 次");
        }
        v.getChildren().addAll(counter,para("本课默写通过    "+attempts,"muted","small"));
        var due=label("复习日期","bold");
        var date=new DatePicker();
        try{date.setValue(LocalDate.parse(store.get("review",id)));}catch(Exception ignored){}
        date.setPromptText("暂未安排");date.setEditable(false);date.setMaxWidth(165);
        date.setOnAction(e->{store.put("repeat",id,0);store.put("review",id,date.getValue()==null?"":date.getValue());owner.app.sidebar.refresh();});
        v.getChildren().add(row(7,due,spacer(),date,btn("清除",()->{date.setValue(null);store.put("review",id,"");},"flat","small")));
        var days=new FlowPane(6,5);
        for(int n:Plan.intervals(store))days.getChildren().add(btn(n+" 天后",()->{
            store.reviewed(id,n);date.setValue(LocalDate.now().plusDays(n));
            store.put("repeat",id,Math.max(0,Arrays.binarySearch(Plan.intervals(store),n)));
            owner.app.sidebar.refresh();owner.app.toast("已安排 "+n+" 天后复习");
        },"small"));
        v.getChildren().add(days);
        var notes=new TextArea(owner.pendingNote==null?store.get("notes",id):owner.pendingNote);
        notes.setWrapText(true);notes.setPromptText("写下这道题的不变量、卡住的地方和下次要验证的反例…");
        notes.setPrefRowCount(8);
        var save=debounce(350,()->{if(!owner.closed){store.put("notes",id,notes.getText());owner.app.sidebar.refresh();}});
        notes.textProperty().addListener((o,a,b)->{owner.pendingNote=b;save.playFromStart();});
        var export=btn("导出 Markdown",()->{owner.save();owner.app.exportNotes();},"soft","small");
        v.getChildren().addAll(row(7,label("学习笔记","section"),spacer(),label("自动保存","dim"),export),notes);
        var errors=store.entries("error").entrySet().stream().filter(k->k.getKey().startsWith(id+"#"))
                .sorted(Comparator.comparingLong((Map.Entry<String,String> e)->Long.parseLong(e.getKey().substring(id.length()+1))).reversed())
                .limit(30).toList();
        if(!errors.isEmpty()){
            v.getChildren().add(label("最近的错误","bold","gold"));
            errors.forEach(k->v.getChildren().add(para(k.getValue(),"row-line","small")));
        }
        return scroll(v);
    }
}
