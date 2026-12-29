package cn.algostudio.library;

import cn.algostudio.core.*;
import java.util.*;
import java.util.regex.Pattern;
import java.util.stream.Stream;
import org.junit.jupiter.api.*;
import static org.junit.jupiter.api.Assertions.*;

/** Check the text visible to a C++ learner, including inherited and projected explanations. */
class CppTeachingAuditTest {
    private static final Pattern JAVA_API=Pattern.compile(
            "(?<![A-Za-z0-9_])(?:Java|JDK|JVM|ArrayDeque|ArrayList|LinkedList|StringBuilder|HashMap|HashSet|"
            + "PriorityQueue|StringTokenizer|charAt|substring|startsWith|getOrDefault|[cC]omparingInt)(?![A-Za-z0-9_])"
            + "|(?:Integer|Long|Math|Arrays|Collections|Comparator)\\.|new String\\(|\\.length(?!\\()"
            + "|\\.(?:add|peek|offer|poll|put)\\(");
    private static final Pattern POINTER_AS_OBJECT=Pattern.compile(
            "(?<![A-Za-z0-9_])(?:a|b|p|q|cur|fast|slow|before|victim|node|left|right|prev)"
            + "\\.(?:next|prev|left|right|random)(?![A-Za-z0-9_])");

    private static void audit(String where,String text){
        assertFalse(text.isBlank(),where);
        // A deliberate cross-language comparison may name both APIs, e.g. substring and substr.
        if(!(text.contains("Java") && text.contains("C++"))){
            assertFalse(JAVA_API.matcher(text).find(),()->where+"  "+text);
        }
        assertFalse(POINTER_AS_OBJECT.matcher(text).find(),()->where+"  "+text);
    }

    @TestFactory Stream<DynamicTest> guidesNotesAndCaptions(){
        return Catalog.all().stream().map(base->DynamicTest.dynamicTest(base.id(),()->{
            String id=base.id();
            Lesson cpp=CppCatalog.get(id);
            assertEquals(base.scenario(),cpp.scenario());
            var fields=List.of(cpp.scenario(),cpp.format(),cpp.prerequisite(),cpp.principle(),cpp.proof(),
                    cpp.variables(),cpp.invariant(),cpp.time(),cpp.space(),cpp.boundary(),cpp.mistakes(),cpp.pitch());
            for(String field:fields)audit(id,field);
            cpp.notes().forEach((n,text)->audit(id+" L"+n,text));
            for(Example ex:base.examples()){
                Trace trace=base.algorithm().run(ex.input());
                for(int i=0;i<trace.size();i++){
                    Frame f=trace.at(i);
                    String where=id+" #"+f.number();
                    if(f.op()!=Op.OUTPUT)audit(where,CppCatalog.caption(id,f.explanation()));
                    if(f.quiz()!=null){
                        audit(where,CppCatalog.caption(id,f.quiz().question()));
                        audit(where,CppCatalog.caption(id,f.quiz().reason()));
                    }
                }
            }
        }));
    }

    @Test void explanationsDescribeTheCppOperations(){
        for(String id:List.of("inorder","preorder","postorder")){
            Lesson tree=CppCatalog.get(id);
            assertTrue(tree.solution().contains("ans.push_back(node->val)"));
            assertTrue(tree.mistakes().contains("push_back"));
            assertTrue(tree.mistakes().contains("nullptr"));
            assertTrue(tree.format().contains("null"),"The input token must remain null");
        }
        assertTrue(CppCatalog.get("reverse").mistakes().contains("cur->next"));
        assertTrue(CppCatalog.get("double-editor").variables().contains("dummy.next"));
        assertTrue(CppCatalog.get("double-editor").variables().contains("left->next"));
        assertTrue(CppCatalog.get("hash-editor").invariant().contains("prev->next.get()"));
        assertTrue(CppCatalog.get("kth-largest-heap").variables().contains("high.top()"));
        assertTrue(CppCatalog.get("two-sum").variables().contains("j->second"));
        assertTrue(CppCatalog.get("palindrome-cut").mistakes().contains("end - start + 1"));
        assertTrue(CppCatalog.get("word-break").prerequisite().contains("s.compare("));
        assertTrue(CppCatalog.get("bfs").mistakes().contains("front"));
        assertFalse(CppCatalog.get("bfs").mistakes().contains("offer"));
        assertTrue(CppCatalog.get("queue-editor").format().contains("offer"),"offer is a valid input command");
    }

    @Test void notesFollowTheActualCppPointerNames() {
        // A new lesson may use a different variable name from the original linked lists.
        // Derive the pointer spellings from the listing. Sentinels may use object syntax.
        var field = Pattern.compile("(?<![A-Za-z0-9_])([A-Za-z_][A-Za-z0-9_]*)->"
                + "(left|right|next|prev|val|random|neighbors|children|parent)(?![A-Za-z0-9_])");
        int checked = 0;
        for (var item : Catalog.all()) {
            var lesson = CppCatalog.get(item.id());
            String source = lesson.solution();
            var accesses = field.matcher(source);
            var pointerOnly = new HashSet<String>();
            while (accesses.find()) {
                String dotted = accesses.group(1) + "." + accesses.group(2);
                if (!source.contains(dotted)) pointerOnly.add(dotted);
            }
            for (String name : pointerOnly) {
                checked++;
                var wrong = Pattern.compile("(?<![A-Za-z0-9_])" + Pattern.quote(name) + "(?![A-Za-z0-9_])");
                lesson.notes().forEach((line, note) ->
                        assertFalse(wrong.matcher(note).find(), () -> item.id()+" L"+line+"  "+note));
            }
        }
        assertTrue(checked > 0);
    }

    @Test void costsIncludeTheActualStorageAndComparisons(){
        for(String id:List.of("bubble","insertion","selection","quick","merge","heap-sort")){
            Lesson lesson=CppCatalog.get(id);
            assertTrue(lesson.space().contains("副本"),id);
            assertTrue(lesson.space().contains("O(n)"),id);
        }
        for(String id:List.of("merge-intervals","non-overlap","kruskal")){
            Lesson lesson=CppCatalog.get(id);
            assertTrue(lesson.solution().contains("stable_sort("),id);
            assertTrue(lesson.time().contains("log²"),id);
        }
        assertTrue(CppCatalog.get("min-stack").time().contains("vector"));
        assertTrue(CppCatalog.get("median-two").space().contains("span"));
    }

    @Test void userTextDoesNotBecomeSourceCode(){
        String text="「long」与「HashMap」也可以是输入，Math.min 和 ArrayList 同样保留。";
        for(String id:List.of("unique","min-cover","decode-string","kmp","partition","anagrams","word-break")){
            assertEquals(text,CppCatalog.caption(id,text),id);
        }
    }

    @TestFactory Stream<DynamicTest> nativeReplayKeepsLearnerText() {
        if(System.getProperty("algostudio.cpp.runner")==null)return Stream.empty();
        record Case(String id,String input){}
        return Stream.of(new Case("decode-string","1[long]"),new Case("decode-string","HashMap"),
                new Case("min-cover","aMath.minb\nMath.min"),new Case("min-cover","ArrayList\nArrayList"),
                new Case("unique","long"),new Case("word-break","long\nlong"))
                .map(ex->DynamicTest.dynamicTest(ex.id()+" "+ex.input().replace('\n',' '),()->{
                    var base=Catalog.get(ex.id()).algorithm().run(ex.input());
                    var cpp=CppCatalog.get(ex.id()).algorithm().run(ex.input());
                    assertEquals(base.result(),cpp.result());
                    assertEquals(base.size(),cpp.size());
                    for(int i=0;i<base.size();i++){
                        Frame expected=base.at(i),actual=cpp.at(i);
                        // The sample text and output must remain verbatim even if it looks like a Java API.
                        if(expected.op()==Op.OUTPUT || expected.explanation().matches(".*(long|HashMap|Math\\.min|ArrayList).*")){
                            assertEquals(expected.explanation(),actual.explanation());
                        }
                    }
                }));
    }
}
