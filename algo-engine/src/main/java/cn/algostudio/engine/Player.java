package cn.algostudio.engine;

import cn.algostudio.core.*;
import java.util.*;

/** UI-thread confined state. The UI uses a single pulse source irrespective of play/pause count. */
public final class Player {
    public enum Action { NONE, FRAME, BREAK, QUIZ, END }
    public static final List<Double> SPEEDS=PlaybackRates.VALUES;
    private Trace trace;
    private int index;
    private boolean playing,predict;
    private double speed=1;
    private long lastPulse;
    private int permitted=-1;
    private Quiz question;
    private Set<Integer> breaks=Set.of();
    public void load(Trace trace) {
        if(trace.size()==0) throw new IllegalArgumentException("至少需要一个事件");
        this.trace=trace; index=0; pause(); breaks=Set.of(); clearQuestion();
    }
    public Frame frame(){ return trace.at(index); }
    public Trace trace(){ return trace; }
    public int index(){ return index; }
    public void setBreaks(Set<Integer> breaks){ this.breaks=Set.copyOf(breaks); }
    public void setPredict(boolean on){ predict=on; if(!on)clearQuestion(); }
    public boolean predicting(){ return predict; }
    public Quiz question(){ return question; }
    public void reveal(){ question=null; permitted=index+1; }
    private void clearQuestion(){ question=null; permitted=-1; }
    public void play() {
        if(trace==null||question!=null||playing)return;
        if(index==trace.size()-1) seek(0);
        playing=trace.size()>1;
        lastPulse=0;
    }
    public void pause(){ playing=false;lastPulse=0; }
    public boolean playing(){return playing;}
    public void speed(double value) { if(!SPEEDS.contains(value))throw new IllegalArgumentException("无效倍速"); speed=value; }
    public double speed(){return speed;}
    public double stepMillis(){return 1050d/speed;}
    public void seek(int target){ pause();clearQuestion();index=Math.clamp(target,0,trace.size()-1); }
    public void previous(){seek(index-1);}
    public Action next(){pause();return advance(false);}
    public Action key(){
        pause();
        int target=index+1;
        while(target<trace.size()-1 && trace.at(target).quiz()==null && !switch(trace.at(target).op()) {
            case COMMAND,SWAP,UPDATE_DP,UPDATE_EDGE,BACKTRACK,OUTPUT,RETURN_FUNCTION,PRUNE -> true;
            default -> false;
        }) target++;
        if(target>index+1)seek(target-1);
        return advance(false);
    }
    public Action tick(long nanos) {
        if(!playing)return Action.NONE;
        if(lastPulse==0) lastPulse=nanos;
        if(nanos-lastPulse<stepMillis()*1_000_000d)return Action.NONE;
        lastPulse=nanos;
        return advance(true);
    }
    private Action advance(boolean honorBreak) {
        if(index+1>=trace.size()){pause();return Action.END;}
        Frame next=trace.at(index+1);
        if(predict && next.quiz()!=null && permitted!=index+1) {
            question=next.quiz(); pause(); return Action.QUIZ;
        }
        clearQuestion(); index++;
        if(index==trace.size()-1){pause();return Action.END;}
        if(honorBreak && breaks.contains(next.line())){pause();return Action.BREAK;}
        return Action.FRAME;
    }
}
