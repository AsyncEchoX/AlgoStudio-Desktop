package cn.algostudio.library;

import static org.junit.jupiter.api.Assertions.*;
import java.util.*;
import java.util.stream.Collectors;
import org.junit.jupiter.api.Test;

class LeetCodeTest {
    private static LeetCode.Item single(String text){
        var rows=LeetCode.search(text).toList();
        assertEquals(1,rows.size(),text);
        return rows.getFirst();
    }
    @Test void publicSnapshot(){
        var entries=LeetCode.all();
        assertEquals(4545,entries.size());
        assertEquals(4545,entries.stream().map(LeetCode.Item::id).distinct().count());
        assertEquals(4018,entries.stream().filter(e->e.section()==LeetCode.Section.Algorithms).count());
        assertEquals(323,LeetCode.search("SQL").count());
        assertEquals(218,entries.stream().filter(e->e.database()&&e.paid()).count());
        assertEquals("maximum-score-with-switching-and-decay-penalties-ii",single("4152").slug());
        assertEquals("两数之和",single(" #1 ").title());
        assertEquals("1",single("力扣 1").code());
        assertEquals("LCR 141",single("LCR141").code());
        assertEquals("面试题 01.01",single("面试题01.01").code());
        assertEquals("LCP 02",single("LCP 02").code());
        assertEquals(0,LeetCode.search("#0000").count());
        assertTrue(LeetCode.search("哈希表 two sum").anyMatch(e->e.code().equals("1")));
        assertTrue(LeetCode.search("ct9999999999999").findAny().isEmpty());
    }
    @Test void canonicalIdentifiersAndRankFilters(){
        var e=single("ct908");
        assertEquals("1484",e.code());
        assertTrue(e.database());
        assertEquals("clone-binary-tree-with-random-pointer",single("#1485").slug());
        assertFalse(single("lc1485").database());
        assertEquals("3",single("ct1").code());
        assertNotEquals(single("ct3"),single("ct298"));
        var sorting=single("#912");
        assertEquals(4,sorting.ranked().size());
        assertEquals(290,sorting.ranked().getFirst().rank());
        assertEquals(sorting,single("ct9"));
        assertTrue(sorting.inTop(100));
        for(var row:LeetCode.all())for(var method:row.methods()){
            var problem=Problem.of(method.lesson());
            assertFalse(problem.related());
            assertEquals(row.slug(),problem.slug());
            assertEquals(row.code(),problem.code());
        }
        for(int cap:List.of(100,300,500,1160)){
            var expected=CodeTop.all().subList(0,cap).stream().flatMap(q->q.methods().stream())
                    .map(m->Problem.of(m.lesson())).filter(p->!p.related()).map(Problem::slug).collect(Collectors.toSet());
            assertEquals(expected,LeetCode.all().stream().filter(row->row.inTop(cap)).map(LeetCode.Item::slug).collect(Collectors.toSet()));
        }
        assertEquals(21,LeetCode.all().stream().filter(q->q.database()&&q.playable()).count());
        assertEquals(1054,LeetCode.all().stream().filter(q->q.section()==LeetCode.Section.Algorithms&&!q.ranked().isEmpty()).count());
    }
}
