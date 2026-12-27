package cn.algostudio.debugger;

import java.util.*;

/** No JDI mirrors survive the suspension event. Displaying history never talks to a live virtual machine. */
record DebugSnapshot(int number, Cause cause, String reason, String thread, int depth, List<Frame> frames,
                     Map<Long, ObjectView> objects, String stdout, String stderr, boolean truncated) {
    enum Cause { ENTRY, STEP, BREAKPOINT, EXCEPTION }
    DebugSnapshot { frames = List.copyOf(frames); objects = Map.copyOf(objects); }
    int line() { return frames.isEmpty() ? 0 : frames.getFirst().line(); }
    Frame priorFrame(Frame current, DebugSnapshot previous) {
        if (previous == null || !thread.equals(previous.thread())) return null;
        int index = frames.indexOf(current);
        if (index < 0) return null;
        int offset = index + previous.depth() - depth;
        if (offset < 0 || offset >= previous.frames().size()) return null;
        var old = previous.frames().get(offset);
        return old.method().equals(current.method()) ? old : null;
    }
    record Frame(String method, int line, Map<String, Variable> variables) {
        Frame { variables = Collections.unmodifiableMap(new LinkedHashMap<>(variables)); }
        @Override public String toString() { return method + "   ·   行 " + line; }
    }
    record Variable(String type, String text, long id) {
        boolean reference() { return id != 0; }
        String label() { return reference() ? text + "  #" + id : text; }
    }
    enum Kind { ARRAY, STRING, COLLECTION, QUEUE, STACK, HEAP, MAP, SET, LIST_NODE, TREE_NODE, OBJECT, IO }
    record Entry(Variable key, Variable value) {}
    record ObjectView(long id, String type, Kind kind, int total, Map<String, Variable> fields,
                      List<Variable> items, List<Entry> entries) {
        ObjectView {
            fields = Collections.unmodifiableMap(new LinkedHashMap<>(fields));
            items = List.copyOf(items);
            entries = List.copyOf(entries);
        }
    }

    static String simpleType(String typeName) {
        String result = typeName.substring(typeName.lastIndexOf('.') + 1);
        return result.substring(result.lastIndexOf('$') + 1);
    }
}
