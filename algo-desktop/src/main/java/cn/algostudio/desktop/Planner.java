package cn.algostudio.desktop;

import cn.algostudio.core.*;
import cn.algostudio.library.Catalog;
import cn.algostudio.storage.*;
import javafx.geometry.*;
import javafx.scene.control.*;
import javafx.scene.layout.*;
import java.time.LocalDate;
import java.util.*;
import static cn.algostudio.desktop.Fx.*;

final class Planner extends BorderPane {
    final AlgoStudio app;
    final Store store;
    private final VBox weeks=new VBox(3),review=new VBox(7);
    private final Label counts=label("","muted","small");
    private final TextField days=new TextField();
    private final ScrollPane reviewScroll=scroll(review);
    private final Label feedback=para("","muted","small");
    Planner(AlgoStudio app){
        this.app=app;store=app.store;
        style(this,"panel");
        var split=new SplitPane(scroll(weeks),reviewScroll);split.setDividerPositions(.59);
        setCenter(split);
        review.setPadding(new Insets(16));
        weeks.setPadding(new Insets(12,16,20,16));
        var summary=style(row(14,label("42 天学习计划","subtitle"),counts,spacer(),btn("复习设置",this::configure,"soft","small")),"toolstrip");
        setTop(summary);
        for(int i=1;i<=42;i++) {
            final String id=String.valueOf(i);
            if(i%7==1){
                var group=label("第 "+(i/7+1)+" 周"+(i>=36?"  ·  集中复测":""),
                        "section","green");
                group.setPadding(new Insets(14,4,7,4));weeks.getChildren().add(group);
            }
            var done=new CheckBox("第 "+i+" 天");
            done.setMinWidth(82);done.setSelected(store.flag("planDone",id));
            done.setOnAction(e->{store.put("planDone",id,done.isSelected());summary();});
            var topic=new TextField(store.get("planText",id,Plan.DEFAULT.get(i-1)));
            HBox.setHgrow(topic,Priority.ALWAYS);topic.setMinWidth(40);
            topic.textProperty().addListener((o,a,b)->store.put("planText",id,b));
            hint(topic,"直接编辑当日任务，修改会自动保存");
            var hour=combo(List.of(1,2,3,4,5,6,7,8,9,10,11,12),Math.clamp(store.number("hours",id,5),1,12),
                h->{store.put("hours",id,h);summary();});
            hour.setPrefWidth(61);hour.setMinWidth(53);
            var reset=icon("reset","恢复本日默认任务",()->{
                topic.setText(Plan.DEFAULT.get(Integer.parseInt(id)-1));hour.setValue(5);
            });
            weeks.getChildren().add(style(row(7,done,topic,hour,label("时","muted","small"),reset),"plan-row"));
        }
        refresh();
    }
    private void summary(){
        int done=0;long h=0;
        for(int i=1;i<=42;i++){if(store.flag("planDone",""+i))done++;h+=store.number("hours",""+i,5);}
        long sec=store.entries("time").values().stream().mapToLong(v->{try{return Long.parseLong(v);}catch(Exception e){return 0;}}).sum();
        counts.setText("已完成 "+done+" / 42 天     计划 "+h+" 小时     已学习 "+(sec/3600)+" 小时 "+(sec/60%60)+" 分钟");
    }
    private void configure(){
        days.requestFocus();days.selectAll();
        var sp=reviewScroll;
        sp.setVvalue(0);
    }
    void refresh(){
        summary();review.getChildren().clear();
        days.setText(store.get("prefs","intervals","1,3,7,14,30"));days.setMinWidth(50);HBox.setHgrow(days,Priority.ALWAYS);
        var button=btn("更新间隔",()->{
            try{
                int[] d=Plan.parse(days.getText());
                store.put("prefs","intervals",String.join(",",Arrays.stream(d).mapToObj(String::valueOf).toList()));
                refresh();feedback.setText("已保存，下次安排复习时生效。");
            }catch(Exception e){feedback.setText("请填写 1 至 10 个 1～3650 的整数，用逗号分隔。");}
        },"soft");
        feedback.setText("按天填写间隔。完成一次复习后，将按下一档安排日期。");
        review.getChildren().addAll(label("复习间隔","section"),row(7,days,button),feedback,new Separator());
        var items=Catalog.all().stream().filter(l->!store.get("review",l.id()).isBlank())
             .sorted(Comparator.comparing(l->store.get("review",l.id()))).toList();
        review.getChildren().add(label("复习清单  ·  今天到期 "+items.stream().filter(l->store.due(l.id())).count()+" 课","section"));
        if(items.isEmpty())review.getChildren().add(para("在课程的「笔记与复习」中设置日期。预测或默写出错的课程会自动安排复习。","muted"));
        for(Lesson l:items){
            var b=btn(l.name(),()->app.open(l),"flat");b.setMinWidth(28);
            var when=label(store.get("review",l.id()),store.due(l.id())?"gold":"muted","small");
            var complete=icon("check","已复习，安排下一次",()->{
                int[] schedule=Plan.intervals(store);long i=store.increment("repeat",l.id(),1);
                if(i<0||i>=schedule.length){store.put("review",l.id(),"");store.put("repeat",l.id(),0);}
                else store.reviewed(l.id(),schedule[(int)i]);
                app.sidebar.refresh();refresh();
            });
            review.getChildren().add(style(row(5,b,spacer(),when,complete),"row-line"));
        }
        review.getChildren().addAll(new Separator(),label("掌握程度","section"));
        for(int i=0;i<Store.LEVELS.size();i++){
            int index=i;
            long n=Catalog.all().stream().filter(l->store.mastery(l.id())==index).count();
            var progress=new ProgressBar((double)n/Math.max(1,Catalog.all().size()));progress.setMaxWidth(Double.MAX_VALUE);
            HBox.setHgrow(progress,Priority.ALWAYS);
            var title=label(Store.LEVELS.get(i),"small");title.setMinWidth(82);
            review.getChildren().add(row(8,title,progress,label(n+" 课","small","muted")));
        }
        review.getChildren().addAll(new Separator(),label("最近错题","section"));
        var missed=Catalog.all().stream().filter(l->store.number("miss",l.id(),0)>0)
            .sorted(Comparator.comparingLong((Lesson l)->store.number("miss",l.id(),0)).reversed()).toList();
        if(missed.isEmpty())review.getChildren().add(para("还没有错题记录。","muted"));
        for(var l:missed){
            var b=btn(l.name(),()->{app.open(l);app.current().pages.getSelectionModel().select(StudyView.PERSONAL);},"flat");
            review.getChildren().add(row(7,b,spacer(),label(store.number("miss",l.id(),0)+" 次","gold")));
        }
    }
}
