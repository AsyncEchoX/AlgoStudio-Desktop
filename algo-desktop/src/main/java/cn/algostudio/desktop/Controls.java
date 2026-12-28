package cn.algostudio.desktop;

import cn.algostudio.core.*;
import cn.algostudio.engine.Player;
import javafx.geometry.*;
import javafx.scene.control.*;
import javafx.scene.input.*;
import javafx.scene.layout.*;
import javafx.scene.shape.*;
import javafx.util.Duration;
import java.util.*;
import static cn.algostudio.desktop.Fx.*;

/** Slider and action buttons share the same frame index; scrubbing never runs the player's clock. */
final class Controls extends HBox {
    interface Target {
        void toggle();
        void seek(int i);
        void step();
        void key();
        void nextBreakpoint();
        void speed(double value);
        void reset();
    }
    private final Target target;
    final Slider line=new Slider(0,1,0);
    final Label counter=label("0 / 0","mono","small","muted");
    final Button play;
    private final ComboBox<String> speed;
    private final Button nextKey;
    private final Button first,last,prev,next,breakpoint;
    private final Track track=new Track();
    private boolean updating,wasPlaying;
    private int index,size;
    private Trace trace,other;
    private Set<Integer> marks=Set.of();
    static double motionMillis(double speed){
        return Math.min(820,Math.min(855/speed,470/Math.sqrt(speed)));
    }
    Controls(Target target,double initial){
        this.target=target;
        setSpacing(6);setAlignment(Pos.CENTER_LEFT);style(this,"transport");setMinWidth(0);
        first=icon("first","回到开始 · Home",()->target.seek(0));
        prev=icon("prev","上一步 · ←",()->target.seek(index-1));
        play=id(style(icon("play","播放或暂停 · Space",target::toggle),"play","primary"),"play");
        next=id(icon("next","下一步 · →",target::step),"next");
        last=icon("last","跳到最后 · End",()->target.seek(size-1));
        nextKey=icon("key","下一次关键操作",target::key);
        breakpoint=icon("break","跳到下个断点 · F9",target::nextBreakpoint);
        show(breakpoint,false);
        var reset=icon("reset","重置为默认输入并重新执行",target::reset);
        line.setMinWidth(24);line.setMaxWidth(Double.MAX_VALUE);line.setFocusTraversable(false);line.setBlockIncrement(1);
        line.setId("timeline");line.setAccessibleText("拖动回看任意步骤");
        HBox.setHgrow(track,Priority.ALWAYS);
        line.valueProperty().addListener((o,a,b)->{if(!updating&&size>0&&index!=Math.round(b.doubleValue())) target.seek((int)Math.round(b.doubleValue()));});
        line.addEventFilter(MouseEvent.MOUSE_PRESSED,e->{
            if(e.getButton()==MouseButton.PRIMARY&&size>0){
                line.setValueChanging(true);target.seek(idx(e));e.consume();
            }
        });
        line.addEventFilter(MouseEvent.MOUSE_DRAGGED,e->{
            if(line.isValueChanging()){
                int at=idx(e);if(at!=index)target.seek(at);e.consume();
            }
        });
        line.addEventFilter(MouseEvent.MOUSE_RELEASED,e->{
            if(line.isValueChanging()){
                int at=idx(e);if(at!=index)target.seek(at);line.setValueChanging(false);e.consume();
            }
        });
        var preview=new Tooltip("拖动回看任意步骤");preview.setShowDelay(Duration.millis(180));
        preview.setWrapText(true);preview.setMaxWidth(340);line.setTooltip(preview);
        line.setOnMouseMoved(e->{
            int at=idx(e);
            if(trace==null||other==null&&at>=trace.size()){preview.setText("第 "+(at+1)+" 步");return;}
            if(other!=null){
                preview.setText("第 "+(at+1)+" 步\n左侧  "+summary(trace,at)+"\n右侧  "+summary(other,at));return;
            }
            Frame f=trace.at(at);preview.setText("第 "+(at+1)+" 步      L"+f.line()+"    "+f.op().label+"\n"+f.explanation());
        });
        var labels=Player.SPEEDS.stream().map(PlaybackRates::label).toList();
        var start=Player.SPEEDS.contains(initial)?initial:1.;
        speed=style(combo(labels,PlaybackRates.label(start),s->target.speed(Player.SPEEDS.get(labels.indexOf(s)))),"small");
        speed.setId("playback-speed");
        speed.setAccessibleText("动画速度");
        speed.setPrefWidth(83);speed.setMinWidth(71);hint(speed,"动画速度");
        getChildren().addAll(first,prev,play,next,last,nextKey,breakpoint,track,counter,speed,reset);
        widthProperty().addListener((o,a,b)->{setSpacing(b.doubleValue()<730?2:6);});
    }
    private int idx(MouseEvent e){
        double local=line.sceneToLocal(e.getSceneX(),e.getSceneY()).getX();
        return Math.clamp((int)Math.round((size-1)*(local-6)/Math.max(1,line.getWidth()-12)),0,Math.max(0,size-1));
    }
    void selectSpeed(double value){int i=Player.SPEEDS.indexOf(value);if(i>=0)speed.getSelectionModel().select(i);}
    private String summary(Trace t,int at){
        Frame f=t.at(Math.min(at,t.size()-1));
        return "L"+f.line()+"  "+(at>=t.size()-1?"完成":f.op().label)+"  "+f.explanation();
    }
    void bindTrace(Trace trace,Set<Integer> points){this.trace=trace;other=null;markBreakpoints(points);}
    void bindComparison(Trace left,Trace right){trace=left;other=right;}
    int markerSegments(){return track.breaks.getElements().size()/2;}
    void markBreakpoints(Set<Integer> points){
        show(breakpoint,target instanceof StudyView&&!points.isEmpty());
        if(trace==null||points.isEmpty()){marks=Set.of();track.refreshMarkers();return;}
        Set<Integer> hits=new LinkedHashSet<>();
        for(int i=0;i<trace.size();i++)if(points.contains(trace.at(i).line())&&trace.at(i).op()!=Op.OUTPUT)hits.add(i);
        marks=hits;track.refreshMarkers();
    }
    void markPositions(Set<Integer> points){
        marks=new TreeSet<>(points);show(breakpoint,!points.isEmpty());track.refreshMarkers();
    }
    void update(int position,int total,boolean playing) {
        updating=true;
        index=position;size=total;
        if(wasPlaying!=playing){
            wasPlaying=playing;play.setGraphic(glyph(playing?"pause":"play"));
            play.setAccessibleText((playing?"暂停":"播放")+" · Space");
        }
        line.setMax(Math.max(1,total-1));line.setValue(index);track.progress();
        counter.setText((total==0?0:position+1)+" / "+total);
        first.setDisable(position==0);prev.setDisable(position==0);
        next.setDisable(position+1>=total);nextKey.setDisable(position+1>=total);last.setDisable(position+1>=total);
        updating=false;
    }
    /** Reuse a pair of shapes instead of generating and parsing a CSS gradient at every pulse. */
    private final class Track extends StackPane {
        final Rectangle rail=style(new Rectangle(),"time-rail"),filled=style(new Rectangle(),"time-fill");
        final Path breaks=style(new Path(),"time-break");
        Track(){
            for(Rectangle r:List.of(rail,filled)){
                r.setManaged(false);r.setMouseTransparent(true);r.setArcWidth(5);r.setArcHeight(5);r.setHeight(5);
            }
            breaks.setMouseTransparent(true);breaks.setManaged(false);
            setMinWidth(38);setMaxWidth(Double.MAX_VALUE);
            getChildren().addAll(rail,filled,line,breaks);
            widthProperty().addListener((o,a,b)->refreshMarkers());
            heightProperty().addListener((o,a,b)->refreshMarkers());
        }
        void progress(){filled.setWidth(Math.max(0,getWidth()-12)*index/Math.max(1,size-1));}
        void refreshMarkers(){
            breaks.getElements().clear();if(trace==null||marks.isEmpty())return;
            int old=-10;
            for(int i:marks){
                int x=6+(int)Math.round(Math.max(0,getWidth()-12)*i/Math.max(1,Math.max(trace.size(),other==null?0:other.size())-1));
                if(x-old<3)continue;
                double y=getHeight()/2-6;
                breaks.getElements().addAll(new MoveTo(x,y-3),new LineTo(x,y+1));
                old=x;
            }
        }
        @Override protected void layoutChildren(){
            super.layoutChildren();
            for(Rectangle r:List.of(rail,filled)){r.setX(6);r.setY(Math.round(getHeight()/2-2.5));}
            rail.setWidth(Math.max(0,getWidth()-12));progress();
        }
    }
}
