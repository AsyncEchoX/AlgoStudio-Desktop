package cn.algostudio.debugger;

import cn.algostudio.core.Board;
import cn.algostudio.core.Board.*;
import cn.algostudio.renderer.VisualBoard;
import java.util.*;

import static cn.algostudio.debugger.DebugSnapshot.*;

/** Adapts captured runtime data to the regular renderer, without inferring program semantics from source code. */
final class SnapshotBoard {
    private final Map<Long, ObjectView> objects;
    private final Frame frame;
    private final Frame past;
    private final List<Lane> lanes = new ArrayList<>();
    private final List<Grid> grids = new ArrayList<>();
    private final List<Network> graphs = new ArrayList<>();
    private final Set<Long> included = new HashSet<>();
    private final Set<String> pointers;
    private final Map<Long, ObjectView> before;
    private final Map<String, Map<Integer,Long>> identities = new HashMap<>();
    private final Relation selection;
    record Relation(long source, long target, String field) {
        boolean includes(long id) { return id != 0 && (id == source || id == target); }
    }

    SnapshotBoard(DebugSnapshot snapshot, Frame frame, Set<String> marked, DebugSnapshot previous, Relation selection) {
        this.objects = snapshot.objects();
        this.frame = frame;
        this.past = snapshot.priorFrame(frame, previous);
        this.pointers = marked;
        this.before = previous == null ? Map.of() : previous.objects();
        this.selection = selection;
    }

    Relation relation(VisualBoard.Selection picked) {
        var ids = identities.get(picked.network());
        if (ids == null || !ids.containsKey(picked.nodeId())) return null;
        long source = ids.get(picked.nodeId());
        if (picked.toId() == null) return new Relation(source, 0, "");
        Long target = ids.get(picked.toId());
        if (target == null) return null;
        String field = picked.label();
        if (objects.get(source).kind() == DebugSnapshot.Kind.TREE_NODE)
            field = "L".equals(field) ? "left" : "R".equals(field) ? "right" : field;
        var ref = objects.get(source).fields().get(field);
        if (ref == null || ref.id() != target) {
            field = objects.get(source).fields().entrySet().stream().filter(e -> e.getValue().id() == target)
                    .map(Map.Entry::getKey).findFirst().orElse(field);
        }
        return new Relation(source, target, field);
    }

    Board draw(String selectedName, Variable focus) {
        if (focus != null) add(selectedName, focus);
        else {
            var roots = new ArrayList<Map.Entry<String, Variable>>();
            Map<Long,Integer> reach = new HashMap<>();
            Map.Entry<String,Variable> receiver = null;
            for (var e : frame.variables().entrySet()) {
                if (e.getKey().equals("args") && e.getValue().text().equals("String[0]")) continue;
                ObjectView view = objects.get(e.getValue().id());
                if (view != null && view.kind() == DebugSnapshot.Kind.IO) continue;
                // A default-constructed Solution is often just an empty receiver. Keep it
                // selectable in the value tree without crowding out the actual arguments.
                if ((e.getKey().equals("this") || e.getKey().equals("self")) && view != null && view.kind() == DebugSnapshot.Kind.OBJECT) {
                    if (!view.fields().isEmpty()) receiver = e;
                    continue;
                }
                if (e.getValue().reference()) roots.add(e);
                if (view != null && (view.kind() == DebugSnapshot.Kind.LIST_NODE || view.kind() == DebugSnapshot.Kind.TREE_NODE))
                    reach.computeIfAbsent(view.id(), this::nodeCount);
            }
            // A nested block's 'next' or 'child' can precede the outer root in DWARF.
            // Visit a full chain/tree first so its aliases do not become duplicate graphs.
            roots.sort(Comparator.comparingInt(e -> -reach.getOrDefault(e.getValue().id(), 0)));
            for (var e : roots) add(e.getKey(), e.getValue());
            if (roots.isEmpty() && receiver != null) add(receiver.getKey(), receiver.getValue());
            if (lanes.size() <= 2 && grids.isEmpty() && graphs.isEmpty()) scalars();
        }
        return new Board(lanes, graphs, grids);
    }

    private int nodeCount(long first) {
        var seen = new HashSet<Long>();
        var pending = new ArrayDeque<Long>();
        pending.add(first);
        while (!pending.isEmpty()) {
            long id = pending.removeFirst();
            var node = objects.get(id);
            if (node == null || !seen.add(id)) continue;
            var fields = node.kind() == DebugSnapshot.Kind.LIST_NODE ? List.of("next", "prev") : List.of("left", "right");
            for (var name : fields) {
                var child = node.fields().get(name);
                if (child != null && child.reference()) pending.add(child.id());
            }
        }
        return seen.size();
    }

    private void scalars() {
        var values = new ArrayList<String>();
        var changed = new ArrayList<Integer>();
        frame.variables().forEach((name, value) -> {
            if (value.reference()) return;
            if (past != null && !value.equals(past.variables().get(name))) changed.add(values.size());
            values.add(name + " = " + shortLabel(value));
        });
        if (!values.isEmpty()) lanes.add(new Lane(frame.method() + "  ·  可见变量", Board.Kind.RESULT, values, Map.of(),
                -1, -1, changed, List.of(), List.of(), -1, -1));
    }

    private void add(String variable, Variable value) {
        if (value.id() != 0 && !included.add(value.id())) return;
        var object = objects.get(value.id());
        if (object == null) {
            lanes.add(new Lane(variable, Board.Kind.RESULT, List.of(shortLabel(value))));
            return;
        }
        String title = variable + "   #" + value.id();
        var items = object.items();
        switch (object.kind()) {
            case TREE_NODE, LIST_NODE, OBJECT, IO -> graph(title, object);
            case MAP, SET -> {
                var pairs = object.entries().stream().map(e -> e.value() == null ? shortLabel(e.key())
                        : shortLabel(e.key()) + " → " + shortLabel(e.value())).toList();
                lanes.add(new Lane(caption(title, pairs.size(), object.total()), Board.Kind.HASH, pairs));
            }
            default -> {
                if ((object.kind() == DebugSnapshot.Kind.ARRAY || object.kind() == DebugSnapshot.Kind.COLLECTION)
                        && matrix(title, object)) return;
                var kind = switch (object.kind()) {
                    case QUEUE -> Board.Kind.DEQUE;
                    case STACK -> Board.Kind.STACK;
                    case HEAP -> Board.Kind.HEAP;
                    case STRING -> Board.Kind.STRING;
                    default -> Board.Kind.ARRAY;
                };
                var texts = items.stream().map(SnapshotBoard::shortLabel).toList();
                Map<String, Integer> pointers = new LinkedHashMap<>();
                for (String pointerName : this.pointers) {
                    Variable pointer = frame.variables().get(pointerName);
                    if (pointer == null) continue;
                    try {
                        int position = Integer.parseInt(pointer.text());
                        if (position < -1 || position > items.size() || position == items.size() && object.total() > items.size())
                            continue;
                        // These reserved course pointers draw reach intervals. Runtime markers are plain indices.
                        String name = Set.of("curEnd", "farthest").contains(pointerName) ? pointerName + " " : pointerName;
                        pointers.put(name, position);
                    } catch (NumberFormatException ignored) { }
                }
                lanes.add(new Lane(caption(title, items.size(), object.total()), kind, texts, pointers,
                        -1, -1, changedCells(object), List.of(), List.of(), -1, -1));
            }
        }
    }

    private List<Integer> changedCells(ObjectView current) {
        var past = before.get(current.id());
        if (past == null) return List.of();
        List<Integer> changed = new ArrayList<>();
        for (int i = 0; i < current.items().size(); i++) {
            if (i >= past.items().size() || !past.items().get(i).equals(current.items().get(i))) changed.add(i);
        }
        return changed;
    }

    private static String caption(String name, int shown, int total) {
        // A bounded GDB traversal can establish that more items exist without knowing the total.
        if (total == Integer.MAX_VALUE) return name + "   ·   仅显示前 " + shown + " 项";
        return shown == total ? name + "   ·   " + total + " 项" : name + "   ·   " + shown + " / " + total + " 项";
    }

    private static String shortLabel(Variable value) {
        String s = value.text();
        if (value.reference() && (s.endsWith("Node") || s.endsWith("]") || s.equals(value.type()))) return "#" + value.id();
        return s.length() <= 20 ? s : s.substring(0, 19) + "…";
    }

    private boolean matrix(String name, ObjectView grid) {
        if (grid.items().isEmpty() || grid.total() > grid.items().size()) return false;
        int cols = -1;
        List<String> values = new ArrayList<>();
        List<Integer> changed = new ArrayList<>();
        for (var child : grid.items()) {
            var row = objects.get(child.id());
            if (row == null || row.kind() != DebugSnapshot.Kind.ARRAY && row.kind() != DebugSnapshot.Kind.COLLECTION
                    || row.total() != row.items().size()
                    || row.total() == 0) return false;
            if (cols == -1) cols = row.total();
            else if (cols != row.total()) return false;
            for (int index : changedCells(row)) changed.add(values.size() + index);
            for (var cell : row.items()) values.add(shortLabel(cell));
        }
        grids.add(new Grid(name, grid.items().size(), cols, values, changed.isEmpty() ? -1 : changed.removeFirst(), changed, List.of()));
        return true;
    }

    private static int identity(long id, Map<Long,Integer> index) {
        int code = Long.hashCode(id) & Integer.MAX_VALUE;
        while (index.containsValue(code)) code = (code + 1) & Integer.MAX_VALUE;
        return code;
    }

    private void graph(String name, ObjectView root) {
        List<Vertex> nodes = new ArrayList<>();
        List<Edge> links = new ArrayList<>();
        Map<Long, Integer> index = new LinkedHashMap<>();
        Deque<ObjectView> todo = new ArrayDeque<>();
        Shape shape = switch (root.kind()) {
            case TREE_NODE -> Shape.TREE;
            case LIST_NODE -> Shape.LIST;
            default -> Shape.GRAPH;
        };
        todo.add(root);
        index.put(root.id(), identity(root.id(), index));
        boolean limited = false;
        while (!todo.isEmpty()) {
            ObjectView object = todo.removeFirst();
            included.add(object.id());
            int id = index.get(object.id());
            String label = "#" + object.id();
            for (String key : List.of("val", "value", "data")) {
                if (object.fields().containsKey(key)) {
                    label = shortLabel(object.fields().get(key));
                    break;
                }
            }
            boolean chosen = selection != null && selection.includes(object.id());
            boolean changed = before.containsKey(object.id()) && !object.equals(before.get(object.id()));
            nodes.add(new Vertex(id, label, chosen || changed ? Mark.ACTIVE : object == root ? Mark.FOCUS : Mark.NORMAL));
            for (var field : object.fields().entrySet()) {
                long childId = field.getValue().id();
                if (childId == 0) continue;
                ObjectView target = objects.get(childId);
                if (target == null || target.kind() == DebugSnapshot.Kind.STRING) continue;
                if (shape == Shape.TREE && !Set.of("left", "right").contains(field.getKey())) continue;
                if (shape == Shape.LIST && !Set.of("next", "prev").contains(field.getKey())) continue;
                if (!index.containsKey(childId)) {
                    if (index.size() >= 32) { limited = true; continue; }
                    todo.add(target);
                    index.put(childId, identity(childId, index));
                } else if (shape == Shape.TREE) {
                    shape = Shape.GRAPH; // a cyclic or shared child cannot be drawn as an ordinary tree
                }
                String fieldName = shape == Shape.TREE ? (field.getKey().equals("left") ? "L" : "R") : field.getKey();
                boolean picked = selection != null && selection.source() == object.id() && selection.target() == childId
                        && selection.field().equals(field.getKey());
                links.add(new Edge(id, index.get(childId), fieldName, true, picked ? Mark.ACTIVE : Mark.NORMAL));
            }
        }
        Map<String, Integer> aliases = new LinkedHashMap<>();
        frame.variables().forEach((var, reference) -> {
            if (index.containsKey(reference.id())) aliases.put(var, index.get(reference.id()));
        });
        String title = name + (limited ? "   ·   仅展示前 32 个对象" : "");
        Map<Integer,Long> refs = new HashMap<>();
        index.forEach((key, id) -> refs.put(id, key));
        identities.put(title, refs);
        graphs.add(new Network(title, shape, nodes, links, aliases));
        if (root.kind() == DebugSnapshot.Kind.OBJECT || root.kind() == DebugSnapshot.Kind.IO) {
            var entries = root.fields().entrySet().stream().map(e -> e.getKey() + " = " + shortLabel(e.getValue())).toList();
            if (!entries.isEmpty()) lanes.add(new Lane(root.type() + " 字段", Board.Kind.HASH, entries));
        }
    }
}
