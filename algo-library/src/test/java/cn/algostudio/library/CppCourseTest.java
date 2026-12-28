package cn.algostudio.library;

import cn.algostudio.core.*;
import java.nio.file.*;
import java.util.*;
import java.util.stream.*;
import org.junit.jupiter.api.*;
import static org.junit.jupiter.api.Assertions.*;

/** Native programs are executed during a full Windows build, one process per independent example. */
class CppCourseTest {
    static boolean enabled(){return System.getProperty("algostudio.cpp.runner")!=null;}
    static Stream<Lesson> sources(){
        return Catalog.all().stream();
    }
    @TestFactory Stream<DynamicTest> cppLinesAndDualListings(){
        return sources().map(java->DynamicTest.dynamicTest(java.id(),()->{
            Lesson cpp=CppCatalog.get(java.id());
            var unit=CppCatalog.unit(java.id());
            assertTrue(cpp.solution().contains("Solution"));
            assertTrue(cpp.acm().startsWith(cpp.solution()));assertTrue(cpp.acm().contains("int main()"));
            assertFalse(cpp.solution().contains("// @"));
            assertFalse(cpp.template().isBlank());
            var lines=cpp.solution().split("\n");
            for(int i=0;i<lines.length;i++) {
                String line=lines[i].strip();
                if(!line.matches("[{};, ]*"))assertFalse(cpp.notes().getOrDefault(i+1,"").isBlank(),
                        "C++ L"+(i+1)+" 缺逐行说明 "+line);
            }
            for(var ex:java.examples()){
                var events=java.algorithm().run(ex.input());
                for(int i=0;i<events.size();i++){
                    Frame f=events.at(i);int at=unit.locate(f.line());
                    assertTrue(at>0&&at<=lines.length);
                    assertFalse(lines[at-1].contains("= default;"),"事件应定位到创建对象的可执行语句 L"+at);
                    if (java.id().equals("trie") && f.op()==Op.START)
                        assertEquals("Trie tree;",lines[at-1].strip(),"前缀树开始时应高亮字典的实际初始化行");
                    assertFalse(lines[at-1].strip().matches("[{};, ]*"),"C++ 空行 "+at);
                    for(var c:f.stack())assertTrue(unit.locate(c.line())>0);
                    if(f.returned()!=null)assertTrue(unit.locate(f.returned().line())>0);
                }
            }
        }));
    }
    @TestFactory Stream<DynamicTest> nativeResultsAndSynchronizedCursors(){
        if(!enabled())return Stream.empty();
        assertTrue(Files.isRegularFile(NativeCourse.executable()));
        return sources().flatMap(j->{
            var cpp=CppCatalog.get(j.id());
            return cpp.examples().stream().map(example->DynamicTest.dynamicTest(j.id()+" "+example.input().replace('\n','|'),()->{
                Trace t=cpp.algorithm().run(example.input());
                Trace model=j.algorithm().run(example.input());
                assertEquals(example.expected(),t.result());assertEquals(model.size(),t.size());
                for(int i=0;i<t.size();i++){
                    Frame f=t.at(i),src=model.at(i);
                    assertEquals(src.op(),f.op());assertEquals(src.board(),f.board());assertEquals(src.vars(),f.vars());
                    assertEquals(src.stats(),f.stats());assertEquals(src.stack().size(),f.stack().size());
                    assertEquals(CppCatalog.unit(j.id()).locate(src.line()),f.line());
                    var pair=new CppCatalog.SourcePosition(src.line(),f.line(),PythonCatalog.locate(j.id(),src.line()));
                    assertEquals(pair,CppCatalog.sourcePosition(j.id(),t,i));
                    assertEquals(pair,CppCatalog.sourcePosition(j.id(),model,i));
                    assertTrue(cpp.notes().containsKey(f.line()));
                    if(f.quiz()!=null)assertTrue(f.quiz().accepts(f.quiz().answer()));
                }
            }));
        });
    }
}
