package cn.algostudio.library;

import cn.algostudio.core.*;
import java.util.*;
import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.*;

/** An unsuccessful branch must leave a distinct, visible position in both listings. */
class GuardFlowTest {
    private static String source(String id, Frame frame, boolean cpp) {
        int line = cpp ? CppCatalog.unit(id).locate(frame.line()) : frame.line();
        var lesson = cpp ? CppCatalog.get(id) : Catalog.get(id);
        String row = lesson.solution().lines().toList().get(line - 1).strip();
        assertEquals(row, lesson.acm().lines().toList().get(line - 1).strip());
        return row;
    }

    private static void both(String id, Frame frame, String statement) {
        for (boolean cpp : List.of(false, true))
            assertEquals(statement, source(id, frame, cpp), id + " step " + frame.number());
    }

    @Test void coinChangeDistinguishesOversizeFromUnreachable() throws Exception {
        var id = "coin-change";
        var trace = Catalog.get(id).algorithm().run("2\n3");
        assertEquals("-1", trace.result());
        Set<Integer> exits = new LinkedHashSet<>();
        for (int i = 1; i < trace.size(); i++) {
            Frame step = trace.at(i);
            if (step.op() != Op.PRUNE) continue;
            Frame guard = trace.at(i - 1);
            assertEquals(Op.COMPARE, guard.op());
            both(id, step, "continue;");
            assertEquals(guard.line() + 1, step.line());
            assertEquals(guard.vars(), step.vars());
            assertEquals(guard.board(), step.board());
            if ("1".equals(step.vars().get("a"))) {
                both(id, guard, "if (c > a) {");
                assertFalse(step.vars().containsKey("dp[a-c]"));
            } else {
                assertEquals("3", step.vars().get("a"));
                both(id, guard, "if (dp[a - c] == inf) {");
                assertEquals("∞", step.vars().get("dp[a-c]"));
            }
            exits.add(step.line());
        }
        assertEquals(2, exits.size());
    }

    @Test void conflictSkipsOnlyTheRejectedInterval() throws Exception {
        var id = "non-overlap";
        var trace = Catalog.get(id).algorithm().run("1 2;1 2;2 3");
        assertEquals("1", trace.result());
        List<Op> changes = new ArrayList<>();
        for (int i = 1; i < trace.size(); i++) {
            var step = trace.at(i);
            if (step.op() == Op.DELETE) {
                both(id, trace.at(i - 1), "if (cur[0] < end) {");
                both(id, step, "continue;");
                assertEquals("2", step.vars().get("end"));
                assertEquals("1", step.vars().get("kept"));
                assertEquals(Op.READ, trace.at(i + 1).op());
                assertEquals("2", trace.at(i + 1).vars().get("end"));
            }
            if (step.op() == Op.UPDATE_VARIABLE) both(id, step, "end = cur[1];");
            if (Set.of(Op.UPDATE_VARIABLE, Op.INSERT, Op.DELETE).contains(step.op())) changes.add(step.op());
        }
        assertEquals(List.of(Op.UPDATE_VARIABLE, Op.INSERT, Op.DELETE, Op.UPDATE_VARIABLE, Op.INSERT), changes);
    }

    @Test void missingRedBlackKeyDoesNotMutateTheTree() throws Exception {
        var id = "red-black";
        var trace = Catalog.get(id).algorithm().run("-1 2;1 7;-1 2;0 7;-1 7");
        assertEquals("[[1], []]", trace.result());
        int skipped = 0;
        for (int i = 1; i < trace.size(); i++) {
            var f = trace.at(i);
            if (f.op() != Op.EXIT_LOOP || !f.explanation().contains("跳过删除")) continue;
            both(id, f, "continue;");
            assertEquals("2", f.vars().get("key"));
            assertEquals(Op.COMMAND, trace.at(i + 1).op());
            assertEquals(f.vars().get("root"), trace.at(i + 1).vars().get("root"));
            skipped++;
        }
        assertEquals(2, skipped);
    }
}
