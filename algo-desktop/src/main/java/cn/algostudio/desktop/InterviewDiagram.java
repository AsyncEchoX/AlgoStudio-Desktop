package cn.algostudio.desktop;

import java.util.*;
import java.util.function.IntConsumer;
import javafx.animation.*;
import javafx.css.PseudoClass;
import javafx.geometry.Pos;
import javafx.scene.control.*;
import javafx.scene.layout.*;
import javafx.util.Duration;
import static cn.algostudio.desktop.Fx.*;

/** Ordered state cards for Java and transactions. Query bars show row counts, not query cost. */
final class InterviewDiagram {
    private InterviewDiagram(){}
    private static final PseudoClass ON=PseudoClass.getPseudoClass("chosen");

    static VBox picture(InterviewLesson.Picture view,InterviewLesson.Picture previous,double available,boolean reduced){
        var lane=row(6);
        var cards=view.cards();
        for(int i=0;i<cards.size();i++){
            var spec=cards.get(i);
            var head=para(spec.value(),"diagram-value");
            var bottom=para(spec.detail(),"small","muted");
            for(var label:List.of(head,bottom)){
                label.setAlignment(Pos.CENTER);label.setTextAlignment(javafx.scene.text.TextAlignment.CENTER);
            }
            var card=style(new VBox(2,head,bottom),"diagram-card");
            card.setAlignment(Pos.CENTER);card.setMinWidth(0);card.setPrefWidth(0);card.setMaxWidth(Double.MAX_VALUE);
            card.pseudoClassStateChanged(ON,spec.active());
            HBox.setHgrow(card,Priority.ALWAYS);
            lane.getChildren().add(card);
            if(reduced||previous==null||available<=0)continue;
            // Match equal labels by occurrence so duplicate values keep their identities.
            int match=-1;
            long skip=cards.subList(0,i).stream().filter(c->c.value().equals(spec.value())).count();
            for(int k=0;k<previous.cards().size();k++){
                if(previous.cards().get(k).value().equals(spec.value())&&skip--==0){match=k;break;}
            }
            if(match>=0){
                double from=available*((match+.5)/previous.cards().size()-(i+.5)/cards.size());
                if(Math.abs(from)>1){
                    var move=new TranslateTransition(Duration.millis(285),card);
                    move.setFromX(from);move.setToX(0);move.setInterpolator(Interpolator.EASE_BOTH);
                    card.setTranslateX(from);move.play();
                }
            }else{
                var enter=new FadeTransition(Duration.millis(205),card);
                enter.setFromValue(.25);enter.setToValue(1);enter.play();
            }
        }
        return id(new VBox(6,para(view.caption(),"small","bold","dim"),lane),"interview-picture");
    }

    static final class Outline extends TitledPane {
        private final List<Button> choices=new ArrayList<>();
        private final List<ProgressBar> widths=new ArrayList<>();
        private final List<Label> counts=new ArrayList<>();
        private InterviewLesson course;
        private final IntConsumer select;
        private final VBox rows=style(new VBox(3),"interview-outline-rows");

        Outline(IntConsumer select){
            setId("interview-outline");setAnimated(false);setContent(rows);
            setMinWidth(0);setMaxWidth(Double.MAX_VALUE);setFocusTraversable(false);
            this.select=select;
        }
        void update(InterviewLesson lesson,int position,int sample){
            boolean query=lesson.track()==InterviewLesson.Track.QUERY;
            if(lesson!=course){
                course=lesson;choices.clear();widths.clear();counts.clear();rows.getChildren().clear();
                setText(query?"查询步骤 · 各步行数":"步骤导航");
                for(int i=0;i<lesson.steps().size();i++){
                    int index=i;
                    var step=lesson.steps().get(i);
                    var b=btn((i+1)+"   "+step.title(),()->select.accept(index),"outline-row");
                    b.setId("outline-"+i);b.setMinWidth(0);b.setMaxWidth(Double.MAX_VALUE);b.setAlignment(Pos.CENTER_LEFT);
                    hint(b,step.title()+"  ·  第 "+step.line()+" 行");
                    HBox.setHgrow(b,Priority.ALWAYS);
                    choices.add(b);
                    var box=row(8,b);
                    if(query){
                        var bar=new ProgressBar(0);bar.setMinWidth(32);bar.setPrefWidth(86);
                        var count=label("","small","dim");
                        count.setMinWidth(42);count.setAlignment(Pos.CENTER_RIGHT);
                        widths.add(bar);counts.add(count);box.getChildren().addAll(bar,count);
                    }
                    rows.getChildren().add(box);
                }
            }
            int peak=query?lesson.steps().stream().mapToInt(s->s.grid(sample).rows().size()).max().orElse(1):1;
            for(int i=0;i<choices.size();i++){
                choices.get(i).pseudoClassStateChanged(ON,i==position);
                if(query){
                    int count=lesson.steps().get(i).grid(sample).rows().size();
                    widths.get(i).setProgress((double)count/Math.max(1,peak));
                    widths.get(i).pseudoClassStateChanged(ON,i==position);
                    counts.get(i).setText(count+" 行");
                }
            }
        }
    }
}
