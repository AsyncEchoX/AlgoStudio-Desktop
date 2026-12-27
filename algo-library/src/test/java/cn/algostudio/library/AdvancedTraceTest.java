package cn.algostudio.library;

import cn.algostudio.core.*;
import org.junit.jupiter.api.*;
import org.junit.jupiter.api.io.TempDir;
import java.nio.file.Path;
import java.util.*;
import java.util.regex.Pattern;
import java.util.stream.*;
import static org.junit.jupiter.api.Assertions.*;

/** 盯住递归返回后调用者的指针、链表重连时的节点身份、以及步骤的源码定位。 */
final class AdvancedTraceTest {
    private static final List<String> IDS = List.of(
            "merge-lists", "cycle", "cycle-entry", "intersection", "remove-nth", "swap-pairs", "reverse-k",
            "lru", "palindrome-list", "add-lists", "random-copy", "sort-list", "merge-k-lists",
            "level", "depth", "invert", "symmetric", "diameter", "valid-bst", "lca", "path-sum", "max-path",
            "sorted-bst", "kth-bst", "right-view", "flatten", "build-tree", "path-count",
            "trie", "bst", "avl", "red-black", "fenwick", "segment-tree", "compression",
            "list-editor", "double-editor", "ring-editor");
    private static final Pattern INDEX = Pattern.compile("(-?\\d+)");
    private static final Pattern REF = Pattern.compile(".*@(-?\\d+)");

    @Test void standaloneShortMethods(@TempDir Path temp) throws Exception {
        RecTemplateTest.verify(IDS.stream().map(Catalog::get).toList(), temp);
    }

    @TestFactory Stream<DynamicTest> annotatedStepsAndReferences() {
        return IDS.stream().map(id -> DynamicTest.dynamicTest(id, () -> verify(Catalog.get(id))));
    }

    private static void verify(Lesson lesson) throws Exception {
        String[] lines = lesson.solution().split("\n");
        var cpp = CppCatalog.get(lesson.id());
        var unit = CppCatalog.unit(lesson.id());
        String[] nativeLines = cpp.solution().split("\n");
        for (int i = 4; i < lines.length; i++) {
            String code = lines[i].split("//", 2)[0].strip();
            if (!code.isEmpty() && !code.equals("}"))
                assertFalse(lesson.notes().getOrDefault(i + 1, "").isBlank(), "缺少解释，行 " + (i + 1));
        }
        boolean hasQuiz = false;
        for (var example : lesson.examples()) {
            Trace trace = lesson.algorithm().run(example.input());
            for (int i = 0; i < trace.size(); i++) {
                Frame frame = trace.at(i);
                String at = "第 " + frame.number() + " 步，行 " + frame.line();
                assertTrue(lesson.notes().containsKey(frame.line()), at);
                String line = lines[frame.line() - 1].split("//", 2)[0].strip();
                assertFalse(line.isEmpty() || line.equals("}") || line.equals("} else {"), at);
                int nativeLine = unit.locate(frame.line());
                assertTrue(cpp.notes().containsKey(nativeLine), at);
                if (frame.op() == Op.RETURN_FUNCTION) {
                    assertTrue(line.contains("return"), at);
                    assertTrue(nativeLines[nativeLine - 1].contains("return"), at);
                }
                for (Call call : frame.stack()) checkCaller(lines, nativeLines, unit, call, at);
                if (frame.returned() != null) checkCaller(lines, nativeLines, unit, frame.returned(), at);
                hasQuiz |= frame.quiz() != null;
                for (var row : frame.board().lanes()) {
                    int n = row.values().size();
                    row.pointers().forEach((name, index) -> check(frame, name, index, INDEX, at));
                    assertTrue(row.lo() < 0 || row.lo() <= row.hi() && row.hi() <= n, at);
                    for (int cell : row.active()) assertTrue(cell >= 0 && cell < n, at);
                    for (int cell : row.deps()) assertTrue(cell >= 0 && cell < n, at);
                }
                for (var net : frame.board().networks()) {
                    var ids = new HashSet<Integer>();
                    for (var v : net.nodes()) assertTrue(ids.add(v.id()), at);
                    assertTrue(ids.containsAll(net.pointers().values()), at);
                    net.pointers().forEach((name, index) -> check(frame, name, index, REF, at));
                    for (var edge : net.edges()) {
                        assertTrue(ids.contains(edge.from()), at);
                        assertTrue(ids.contains(edge.to()), at);
                    }
                }
            }
        }
        assertTrue(hasQuiz, lesson.id());
    }

    // The caller belongs to the same solution even inside Trie, NumArray and other nested classes.
    private static void checkCaller(String[] java, String[] cpp, CppCatalog.Unit unit, Call call, String at) {
        String method = call.name() + "(";
        assertTrue(java[call.line() - 1].contains(method), at + "，Java 调用点 " + method);
        assertTrue(cpp[unit.locate(call.line()) - 1].contains(method), at + "，C++ 调用点 " + method);
    }

    private static void check(Frame frame, String name, int index, Pattern kind, String at) {
        String value = frame.vars().getOrDefault(name, "");
        if (kind == REF) assertNotEquals("null", value, at + " " + name);
        var matcher = kind.matcher(value);
        if (matcher.matches()) assertEquals(Long.parseLong(matcher.group(1)), index, at + " " + name);
    }
}
