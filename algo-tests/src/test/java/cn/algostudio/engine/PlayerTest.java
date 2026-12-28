package cn.algostudio.engine;

import cn.algostudio.core.*;
import cn.algostudio.library.Catalog;
import java.util.*;
import java.util.concurrent.CancellationException;
import org.junit.jupiter.api.*;
import org.junit.jupiter.api.DynamicTest;
import java.util.stream.Stream;
import static org.junit.jupiter.api.Assertions.*;

class PlayerTest {
    static Trace trace(String id)throws Exception{
        Lesson lesson=Catalog.get(id);
        return lesson.algorithm().run(lesson.examples().getFirst().input());
    }
    @TestFactory Stream<DynamicTest> allSeeking(){
        return Catalog.all().stream().map(l->DynamicTest.dynamicTest(l.id(),()->{
            Trace trace=trace(l.id());
            Player p=new Player();p.load(trace);
            Random r=new Random(39);
            for(int i=0;i<100;i++){
                int k=r.nextInt(trace.size());p.seek(k);
                assertEquals(trace.at(k),p.frame());
                if(k==trace.size()-1)continue;
                p.next();p.previous();
                assertEquals(trace.at(k),p.frame());
            }
        }));
    }
    @Test void timerAndBreakpoint()throws Exception{
        Player p=new Player();Trace trace=trace("binary");p.load(trace);
        p.setBreaks(Set.of(trace.at(2).line()));
        for(int i=0;i<30;i++){p.play();p.play();p.pause();assertEquals(Player.Action.NONE,p.tick(99));}
        p.play();assertEquals(Player.Action.NONE,p.tick(100));
        p.speed(8);
        assertEquals(Player.Action.FRAME,p.tick(150_000_100));
        assertEquals(Player.Action.BREAK,p.tick(300_000_100));assertFalse(p.playing());assertEquals(2,p.index());
        p.play();p.pause();p.next();assertEquals(3,p.index());
        p.seek(-1);assertEquals(0,p.index());p.seek(Integer.MAX_VALUE);assertEquals(trace.size()-1,p.index());
        p.play();assertEquals(0,p.index());p.pause();
        p.setPredict(true);p.key();assertNotNull(p.question());
        assertTrue(p.question().accepts("3"));int i=p.index();
        assertEquals(Player.Action.QUIZ,p.next());assertEquals(i,p.index());
        p.reveal();p.next();assertEquals(i+1,p.index());
        p.load(trace("daily"));assertEquals(0,p.index());assertNull(p.question());
        assertFalse(p.frame().vars().containsKey("left"));
    }
    @Test void halfAndThreeQuarterSpeedKeepEveryStepAndStopAtBreakpoints()throws Exception{
        assertEquals(List.of(.25,.5,.75,1.,1.5,2.,4.,8.),Player.SPEEDS);
        Trace t=trace("reverse");
        Player p=new Player();p.load(t);p.speed(.5);p.play();
        long start=4_000_000_000L;
        assertEquals(Player.Action.NONE,p.tick(start));
        assertEquals(Player.Action.NONE,p.tick(start+2_099_999_999L));
        assertEquals(Player.Action.FRAME,p.tick(start+2_100_000_000L));
        p.speed(.75);
        assertEquals(1,p.index());
        assertTrue(p.playing());
        assertEquals(Player.Action.NONE,p.tick(start+3_499_999_999L));
        assertEquals(Player.Action.FRAME,p.tick(start+3_500_000_000L));
        assertEquals(t.at(2),p.frame());
        p.setBreaks(Set.of(t.at(3).line()));
        assertEquals(Player.Action.BREAK,p.tick(start+4_900_000_000L));
        assertEquals(t.at(3),p.frame());
        assertFalse(p.playing());
        assertEquals(.75,p.speed());
        assertThrows(IllegalArgumentException.class,()->p.speed(.7));
    }
    @Test void sourceAnchors()throws Exception{
        for(var pair:Map.of("reverse","cur.next = prev","preorder","ans.add(node.val)","jump2","if (i == curEnd)","daily","stack.removeLast()","rob","dp[i] = Math.max").entrySet()){
            Lesson l=Catalog.get(pair.getKey());Trace t=trace(l.id());
            String[] lines=l.solution().split("\n");
            boolean seen=false;
            for(int i=0;i<t.size();i++){
                Frame f=t.at(i);
                if(lines[f.line()-1].contains(pair.getValue()))seen=true;
                if(pair.getKey().equals("reverse")&&f.op()==Op.UPDATE_EDGE)assertTrue(lines[f.line()-1].contains(pair.getValue()));
            }
            assertTrue(seen,l.id()+" 未映射到 "+pair.getValue());
        }
    }
    @Test void dataSharingAndFreeze(){
        int[] a=new int[500];
        TraceBuilder b=new TraceBuilder();
        b.row("a",a).step(Op.START,"开始");
        b.row("a",a).step(Op.READ,"无变化");a[42]=3;
        b.row("a",a).step(Op.WRITE,"改动一格");a[42]=99;
        Trace t=b.finish(3,1);
        List<String> left=t.at(0).board().lanes().getFirst().values();
        List<String> right=t.at(2).board().lanes().getFirst().values();
        assertSame(t.at(0).board(),t.at(1).board());
        assertEquals("0",left.get(42));assertEquals("3",right.get(42));
        assertTrue(((Blocks<?>)right).newEntries(left)<60);
        assertThrows(UnsupportedOperationException.class,()->right.set(1,"0"));
        assertThrows(UnsupportedOperationException.class,()->t.last().vars().put("x","test"));
    }
    @Test void cancellation(){
        try{
            Thread.currentThread().interrupt();
            assertThrows(CancellationException.class,()->new TraceBuilder().step(Op.READ,"取消"));
        }finally{Thread.interrupted();}
        assertThrows(IllegalArgumentException.class,()->new TraceBuilder().row("a",new int[10000]));
    }
}
