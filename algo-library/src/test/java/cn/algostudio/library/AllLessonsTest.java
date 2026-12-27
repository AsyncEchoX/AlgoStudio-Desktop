package cn.algostudio.library;

import cn.algostudio.core.*;
import org.junit.jupiter.api.*;
import java.util.*;
import java.util.stream.*;
import static org.junit.jupiter.api.Assertions.*;

class AllLessonsTest {
    @TestFactory Stream<DynamicTest> examples() {
        return Catalog.all().stream().flatMap(l -> l.examples().stream().map(e ->
            DynamicTest.dynamicTest(l.id()+"  "+e.input().replace('\n','|'),()->verify(l,e))));
    }
    static void verify(Lesson lesson, Example ex) throws Exception {
        Trace trace=lesson.algorithm().run(ex.input());
        assertEquals(ex.expected(),trace.result());
        assertEquals(Op.OUTPUT,trace.last().op());
        assertEquals(trace.result().length()<=2048?trace.result():trace.result().substring(0,2048)+"…",
            trace.last().vars().get("结果"));
        assertFalse(trace.at(0).board().equals(Board.EMPTY) && trace.last().board().equals(Board.EMPTY));
        String[] src=lesson.solution().split("\n");
        assertTrue(trace.last().stack().isEmpty());
        for(int i=0;i<trace.size();i++) {
            Frame f=trace.at(i);
            assertEquals(i+1,f.number());
            assertEquals(i+1,f.stats().events());
            assertTrue(f.line()>=1 && f.line()<=src.length,"错误的源码行号 "+f.line());
            assertFalse(src[f.line()-1].isBlank(),"空白行 "+f.line());
            assertFalse(src[f.line()-1].strip().matches("[{};, ]*"),"事件落在空语句 "+f.line());
            assertFalse(f.explanation().isBlank());
            for(Call c:f.stack())assertTrue(c.line()>0&&c.line()<=src.length);
            if(f.returned()!=null)assertTrue(f.returned().line()>0&&f.returned().line()<=src.length);
            if(f.quiz()!=null)assertTrue(f.quiz().accepts(f.quiz().answer()));
        }
        int[] hashes=IntStream.range(0,trace.size()).map(i->trace.at(i).hashCode()).toArray();
        Random random=new Random(20261226);
        for(int i=0;i<trace.size()+3;i++) {
            int j=random.nextInt(trace.size());
            assertEquals(hashes[j],trace.at(j).hashCode());
        }
    }

    @Test void hotListHasNoUnresolvedOrMismatchedIds() {
        assertEquals(100,Catalog.hot().size());
        assertEquals(100,Catalog.hot().stream().map(Catalog.Hot::number).distinct().count());
        assertEquals(100,Catalog.hot().stream().map(Catalog.Hot::slug).distinct().count());
        for(var entry:Catalog.hot()){
            Lesson lesson=Catalog.byNumber(entry.number()).orElseThrow();
            assertEquals(entry.slug(),lesson.slug(),entry.name());
            assertEquals("https://leetcode.cn/problems/"+entry.slug()+"/",lesson.link());
        }
        assertEquals("range-search",Catalog.byNumber(34).orElseThrow().id());
        assertEquals("rob",Catalog.byNumber(198).orElseThrow().id());
    }
    @Test void callSiteAndReturnSnapshots() throws Exception {
        Lesson lesson=Catalog.get("combine");
        String[] lines=lesson.solution().split("\n");
        Trace t=lesson.algorithm().run("4\n2");
        Frame deepest=IntStream.range(0,t.size()).mapToObj(t::at).filter(f->f.stack().size()==3).findFirst().orElseThrow();
        assertTrue(lines[deepest.stack().getFirst().line()-1].contains("dfs(1,"));
        assertTrue(lines[deepest.stack().getLast().line()-1].contains("dfs(x + 1,"));
        Frame returned=IntStream.range(0,t.size()).mapToObj(t::at).filter(f->f.returned()!=null).findFirst().orElseThrow();
        assertEquals(2,returned.stack().size());
        assertEquals("void",returned.returned().result());
        assertEquals("[1, 2]",returned.returned().locals().get("path"));
        assertEquals(3,deepest.stack().size());
        assertEquals("[1, 2]",deepest.stack().getLast().locals().get("path"));
    }
    @Test void tasksAreDistinctInEachLanguageAndNonEmpty(){
        Set<String> goals=new HashSet<>();
        for(Lesson l:Catalog.all()){
            assertTrue(l.scenario().length()>=12,l.id());
            assertTrue(goals.add(l.scenario()),l.id());
            assertEquals(l.scenario(),CppCatalog.get(l.id()).scenario());
        }
    }
    @TestFactory Stream<DynamicTest> metadata(){
        return Catalog.all().stream().map(l->DynamicTest.dynamicTest(l.id(),()->{
            assertTrue(l.examples().size()>=3);
            String[] lines=l.solution().split("\n");
            for(int n=1;n<=lines.length;n++)if(!lines[n-1].strip().matches("[{};]*"))
                assertFalse(l.notes().getOrDefault(n,"").isBlank(),"缺少逐行说明 L"+n);
            Trace demo=l.algorithm().run(l.examples().getFirst().input());
            assertTrue(IntStream.range(1,demo.size()).anyMatch(i->demo.at(i).quiz()!=null),"首个样例未包含预测");
            assertFalse(l.notes().isEmpty());
            assertTrue(l.acm().startsWith(l.solution()));
            assertFalse(l.solution().contains("//>"));
            assertFalse(l.solution().contains("//<"));
            assertTrue(l.acm().contains("StringTokenizer"));
            assertFalse(l.template().isEmpty());
            assertTrue(l.difficulty()>=1&&l.difficulty()<=3);
            assertTrue(l.examples().stream().distinct().count()>=3);
        }));
    }
}