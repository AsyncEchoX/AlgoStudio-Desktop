package cn.algostudio.library;

import cn.algostudio.core.Language;
import org.junit.jupiter.api.Test;
import java.util.*;
import static org.junit.jupiter.api.Assertions.*;

class QuestionTest {
    @Test void statementsCanBeCopiedBeforeReadingAnySolution() {
        int cases=0;
        for(var base:Catalog.all()) {
            var q=Question.of(base.id());
            assertTrue(q.title().length()>=2&&q.body().length()>=25&&q.constraints().length()>=15
                    &&q.exampleNote().length()>=15,base.id());
            assertTrue(q.body().matches(".*[。？！]$"),base.id());
            assertFalse(q.body().contains("TODO")||q.constraints().contains("TODO")||q.exampleNote().contains("TODO"));
            var f=CodeTopFrequency.of(base.id());
            for(var lang:Language.values()) {
                var l=Catalog.get(base.id(),lang);
                var text=q.text(l);
                assertEquals(base.examples(),l.examples());
                for(String part:List.of(q.title(),q.body(),q.constraints(),q.exampleNote(),l.format(),Problem.of(l).url(),
                        f.heading(),CodeTop.DATE))assertTrue(text.contains(part),base.id()+" "+lang);
                assertFalse(text.contains(l.solution()));
                int n=0;
                for(var ex:l.examples()){
                    assertTrue(text.contains("示例 "+(++n)+"\n输入\n"+Question.show(ex.input())
                            +"\n输出\n"+Question.show(ex.expected())),base.id());
                    cases++;
                }
            }
        }
        assertEquals(3 * Catalog.expected("samples"),cases);
        var database=new HashSet<String>();
        for(var row:Catalog.read("codetop-database.tsv").lines().skip(1).toList()) {
            String[] fields=row.split("\t");
            CodeTop.atRank(Integer.parseInt(fields[0])).ifPresent(e->{
                for(var m:e.methods()) {
                    assertTrue(database.add(m.id()));
                    var problem=Problem.of(m.lesson());
                    assertEquals(fields[1],problem.code());
                    assertEquals(fields[2],problem.slug());
                    var q=Question.of(m.id());
                    var sql=q.companionSql().orElseThrow();
                    assertTrue(sql.contains("SELECT"),m.id());
                    if(e.rank()==421)assertTrue(sql.contains("Examinations"));
                    if(e.rank()==1050){
                        assertTrue(sql.contains("DELETE FROM Person"),m.id());
                        assertTrue(q.sqlNotice().orElseThrow().contains("实际删除"),m.id());
                    }
                    if(e.rank()==1056){
                        assertTrue(sql.contains(":n"),m.id());
                        assertTrue(q.sqlNotice().orElseThrow().contains(":n"),m.id());
                    }
                    assertEquals(e.rank()==1050||e.rank()==1056,q.sqlNotice().isPresent(),m.id());
                    assertFalse(q.text(m.lesson()).contains(sql),m.id());
                }
            });
        }
        assertTrue(database.containsAll(List.of("exams-aggregate","exams-correlated")));
        assertEquals(database.size(),Catalog.all().stream().filter(l->Question.of(l.id()).companionSql().isPresent()).count());
        assertEquals(Question.of("unique").title(),Question.of("unique-set").title());
        assertThrows(IllegalArgumentException.class,()->Question.of("unique").text(Catalog.get("daily")));
    }

    @Test void distinguishExactRanksSupplementarySortsRelatedExercisesAndMissingData() {
        var counts=new EnumMap<CodeTopFrequency.Kind,Integer>(CodeTopFrequency.Kind.class);
        var keys=new HashSet<String>();
        for(var l:Catalog.all()){
            var f=CodeTopFrequency.of(l.id());
            counts.merge(f.kind(),1,Integer::sum);
            if(f.direct())keys.add(f.key());
            if(f.frequency().isEmpty()){
                assertFalse(f.direct());
                assertTrue(f.rank().isEmpty()&&f.badge().contains("未收录"));
                assertFalse(f.badge().contains("0 次"));
            }else{
                assertTrue(f.rank().getAsInt()>0&&f.frequency().getAsInt()>0);
                assertTrue(f.badge().contains(f.frequency().getAsInt()+" 次"));
                if(!f.direct())assertTrue(f.badge().startsWith("关联")&&f.detail().contains(f.sourceTitle()));
            }
            var top=CodeTop.forProblem(l.id());
            assertEquals(top.isPresent(),f.kind()==CodeTopFrequency.Kind.TOP);
            top.ifPresent(item->{
                assertEquals(item.badge(),f.badge());
                assertEquals(item.heading(),f.heading());
                assertSame(f,CodeTopFrequency.of(item.lessonId()));
            });
        }
        assertEquals(Catalog.expected("directKeys"),keys.size());
        counts.putIfAbsent(CodeTopFrequency.Kind.DIRECT,0);
        assertEquals(Map.of(CodeTopFrequency.Kind.TOP,Catalog.expected("methods"),CodeTopFrequency.Kind.DIRECT,Catalog.expected("direct"),
                CodeTopFrequency.Kind.RELATED,Catalog.expected("related"),CodeTopFrequency.Kind.UNLISTED,Catalog.expected("unlisted")),counts);
        assertEquals("CT 101 · 65 次",CodeTopFrequency.of("daily").badge());
        assertEquals("CT 102 · 64 次",CodeTopFrequency.of("heap-sort").badge());
        assertEquals("CT 121 · 50 次",CodeTopFrequency.of("merge").badge());
        assertEquals("补充题4",CodeTopFrequency.of("quick").key());
        assertEquals("28",CodeTopFrequency.of("kmp").key());
        assertEquals("323",CodeTopFrequency.of("union-find").key());
        assertEquals("关联 CT · 153 次",CodeTopFrequency.of("linear").badge());
        assertEquals("CT 未收录",CodeTopFrequency.of("dfs").badge());
        assertEquals(CodeTopFrequency.of("segment-tree"),CodeTopFrequency.of("fenwick"));
    }
}
