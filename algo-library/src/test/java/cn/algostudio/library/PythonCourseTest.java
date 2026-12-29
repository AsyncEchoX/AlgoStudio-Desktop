package cn.algostudio.library;

import cn.algostudio.core.*;
import java.util.*;
import java.util.stream.Stream;
import org.junit.jupiter.api.*;
import org.junit.jupiter.api.condition.EnabledIfSystemProperty;
import static org.junit.jupiter.api.Assertions.*;

class PythonCourseTest {
    @Test void descriptionsMatchPythonSemanticsAndKeepLiteralInputTokens() {
        assertTrue(PythonCatalog.get("group-anagrams").principle().contains("元组"));
        assertTrue(PythonCatalog.get("group-anagrams").notes().get(8).contains("元组"));
        assertTrue(PythonCatalog.get("binary").notes().get(5).contains("//"));
        assertTrue(PythonCatalog.get("kth-largest-heap").variables().contains("high[0]"));
        assertTrue(PythonCatalog.get("reverse").boundary().contains("None"));
        assertTrue(PythonCatalog.get("inorder").format().contains("null"));
        for (var id : List.of("ct958-ordered","ct958-prefix")) {
            assertTrue(PythonCatalog.get(id).boundary().contains("返回 None，ACM 程序输出 null"));
            assertTrue(CppCatalog.get(id).boundary().contains("返回 nullopt，ACM 程序输出 null"));
            assertTrue(Catalog.get(id).examples().stream().anyMatch(ex -> ex.expected().equals("null")));
        }
        for (var base : Catalog.all()) {
            var py = PythonCatalog.get(base.id());
            String words = String.join("\n",py.prerequisite(),py.principle(),py.variables(),py.invariant(),
                    py.time(),py.space(),py.boundary(),py.mistakes(),String.join("\n",py.notes().values()));
            for (String token : List.of("getOrDefault","startsWith","comparingInt","high.peek()","q.size()",
                    "ans.add ","w.length()","path.length()","B.length","返回 null","先转 64 位再减")) {
                assertFalse(words.contains(token),base.id()+" "+token);
            }
        }
    }
    @TestFactory Stream<DynamicTest> everyListingExplainsItsEventsAndKeepsTheOtherCursors() {
        return Catalog.all().stream().map(base -> DynamicTest.dynamicTest(base.id(), () -> {
            String id=base.id();
            assertTrue(PythonCatalog.contains(id));
            var unit=PythonCatalog.unit(id);
            var py=Catalog.get(id,Language.PYTHON);
            assertSame(PythonCatalog.get(id),py);
            assertSame(Catalog.get(id),Catalog.get(id,Language.JAVA));
            assertSame(CppCatalog.get(id),Catalog.get(id,Language.CPP));
            assertEquals(base.link(),py.link());
            assertEquals(base.examples(),py.examples());
            assertTrue(py.acm().startsWith(py.solution()+"\n"));
            assertTrue(py.acm().contains("if __name__ == '__main__':"));
            assertTrue(py.solution().contains("class Solution:"));
            assertFalse(py.solution().contains("# @"));
            assertTrue(py.template().contains("class Solution:"));
            String[] lines=py.solution().split("\n");
            for (int line=1;line<=lines.length;line++) {
                if (lines[line-1].isBlank()) continue;
                assertFalse(py.notes().getOrDefault(line,"").isBlank(),id+" L"+line);
            }
            for (Example example:py.examples()) {
                Trace java=base.algorithm().run(example.input());
                // Parity and standalone tests execute actual code. This checks the projection independently.
                Trace trace=PythonCatalog.project(unit,java,example.expected());
                assertEquals(java.size(),trace.size());
                for (int i=0; i<trace.size(); i++) {
                    Frame f=trace.at(i),src=java.at(i);
                    var pos=CppCatalog.sourcePosition(id,trace,i);
                    assertEquals(CppCatalog.sourcePosition(id,java,i),pos);
                    assertEquals(f.line(),pos.line(Language.PYTHON));
                    assertEquals(src.line(),pos.line(Language.JAVA));
                    assertEquals(CppCatalog.unit(id).locate(src.line()),pos.line(Language.CPP));
                    assertTrue(f.line()>0 && f.line()<=lines.length && !lines[f.line()-1].isBlank());
                    assertEquals(src.op(),f.op());
                    assertSame(src.board(),f.board());
                    assertEquals(src.vars(),f.vars());
                    assertEquals(src.stats(),f.stats());
                    assertEquals(src.stack().stream().map(unit::call).toList(),f.stack());
                    if (f.returned()!=null) assertEquals(unit.call(src.returned()),f.returned());
                    if (f.quiz()!=null) assertTrue(f.quiz().accepts(f.quiz().answer()));
                }
            }
        }));
    }

    @Test @EnabledIfSystemProperty(named="algostudio.cpp.runner",matches=".+")
    void bundledInterpreterExecutesBenchmarksAndRejectsMismatchedInputs() throws Exception {
        assertTrue(PythonRuntime.available());
        for (String id:Catalog.STARS) {
            Lesson l=PythonCatalog.get(id);
            var ex=l.examples().getFirst();
            var t=l.algorithm().run(ex.input());
            assertEquals(ex.expected(),t.result());
            assertEquals(Op.OUTPUT,t.last().op());
            assertEquals(l.examples().getFirst().expected(),t.result());
        }
        assertEquals("2",PythonCatalog.get("kmp").algorithm().run("𠮷😀a🍎b😀𠮷\n😀a").result());
        assertEquals("🍏",PythonCatalog.get("min-cover").algorithm().run("ab🍎cd🍏ef\n🍏").result());
        assertThrows(IllegalArgumentException.class,() -> PythonCatalog.get("binary").algorithm().run("4 1\n1"));
        assertThrows(IllegalArgumentException.class,() -> PythonCourse.run("raise ValueError('数据无效')",""));
        assertEquals("print('用户输入')",PythonCourse.run("print(input())","print('用户输入')"));
    }
}
