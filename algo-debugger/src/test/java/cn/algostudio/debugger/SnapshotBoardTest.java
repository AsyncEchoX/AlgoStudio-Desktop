package cn.algostudio.debugger;

import org.junit.jupiter.api.Test;

import java.util.*;

import static cn.algostudio.debugger.DebugSnapshot.*;
import static org.junit.jupiter.api.Assertions.*;

class SnapshotBoardTest {
    private static final Variable RECEIVER = new Variable("Solution", "Solution", 1);
    private static final ObjectView SOLUTION = new ObjectView(1, "Solution", Kind.OBJECT, 0, Map.of(), List.of(), List.of());
    private static Variable number(int i) { return new Variable("int", Integer.toString(i), 0); }
    private static Variable ref(int id) { return new Variable("Node*", id == 0 ? "nullptr" : "Node", id); }
    private static ObjectView node(int id, int next) {
        return new ObjectView(id, "Node", Kind.LIST_NODE, 2,
                Map.of("next", ref(next), "val", number(id)), List.of(), List.of());
    }
    private static DebugSnapshot sample(Map<String,Variable> locals, ObjectView... objects) {
        Map<Long,ObjectView> table = new HashMap<>();
        for (var o : objects) table.put(o.id(), o);
        return new DebugSnapshot(1, Cause.STEP, "", "main", 1,
                List.of(new Frame("solve()", 1, locals)), table, "", "", false);
    }

    @Test void innerScopeAliasDoesNotDuplicateListAndReceiverRemainsSelectable() {
        Map<String,Variable> locals = new LinkedHashMap<>();
        locals.put("next", ref(3));
        locals.put("this", RECEIVER);
        locals.put("cur", ref(2));
        locals.put("prev", ref(5));
        var state = sample(locals, SOLUTION, node(2,3), node(3,4), node(4,0), node(5,0));
        var frame = state.frames().getFirst();
        var all = new SnapshotBoard(state, frame, Set.of(), null, null).draw("",null);
        assertEquals(2, all.networks().size());
        var list = all.networks().getFirst();
        assertEquals(3, list.nodes().size());
        assertEquals(Set.of("cur","next"), list.pointers().keySet());
        var focused = new SnapshotBoard(state, frame, Set.of(), null, null).draw("this",RECEIVER);
        assertEquals(Set.of("this"), focused.networks().getFirst().pointers().keySet());
    }

    @Test void arraysShowChangedScalarIndicesWithoutDrawingAnEmptyReceiverGraph() {
        var array = new Variable("int[]", "int[3]", 2);
        var view = new ObjectView(2, "int[]", Kind.ARRAY, 3, Map.of(),
                List.of(number(2),number(4),number(8)), List.of());
        var before = sample(Map.of("this",RECEIVER,"nums",array,"i",number(0)), SOLUTION,view);
        var state = sample(Map.of("this",RECEIVER,"nums",array,"i",number(1)), SOLUTION,view);
        var all = new SnapshotBoard(state,state.frames().getFirst(),Set.of("i"),before,null).draw("",null);
        assertTrue(all.networks().isEmpty());
        assertEquals(Map.of("i",1),all.lanes().getFirst().pointers());
        assertEquals(List.of("i = 1"),all.lanes().getLast().values());
        assertEquals(List.of(0),all.lanes().getLast().active());
    }
}
