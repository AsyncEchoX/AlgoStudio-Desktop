package cn.algostudio.debugger;

import com.sun.jdi.*;

import java.util.*;

import static cn.algostudio.debugger.DebugSnapshot.*;

/**
 * Read-only suspended-VM inspector. No method calls, evaluations or user toString() operations.
 * Bounded breadth-first traversal keeps cycles and shared identities intact.
 */
final class SnapshotReader {
    private static final int MAX_FRAMES = 32, MAX_OBJECTS = 96, MAX_ITEMS = 96;
    private static final int MAX_STRING = 256, MAX_FIELDS = 24, MAX_VALUES = 768;
    private static final Set<String> BOXED = Set.of("java.lang.Integer", "java.lang.Long", "java.lang.Character",
            "java.lang.Short", "java.lang.Boolean", "java.lang.Byte", "java.lang.Float", "java.lang.Double");
    private final Map<Long, ObjectView> objects = new LinkedHashMap<>();
    private final Map<Long, Variable> references = new HashMap<>();
    private final Deque<ObjectReference> queue = new ArrayDeque<>();
    private int remaining = MAX_VALUES;
    private boolean truncated;
    private final long deadline = System.nanoTime() + 3_000_000_000L;

    DebugSnapshot read(int number, Cause cause, String reason, ThreadReference thread, Set<String> sources, JvmRun job)
            throws IncompatibleThreadStateException {
        List<Frame> frames = new ArrayList<>();
        int depth = thread.frameCount();
        int inspect = Math.min(depth, MAX_FRAMES);
        truncated = depth > inspect;
        Map<ReferenceType, Map<String,Variable>> shared = new HashMap<>();
        for (StackFrame frame : thread.frames(0, inspect)) {
            Location loc = frame.location();
            String type = loc.declaringType().name();
            if (!sources.contains(type)) continue;
            String method = type.substring(type.lastIndexOf('.') + 1) + "." + loc.method().name() + "()";
            var vars = new LinkedHashMap<String, Variable>();
            if (!full()) {
                try {
                    if (frame.thisObject() != null) vars.put("this", capture(frame.thisObject(), type));
                    List<LocalVariable> visible = frame.visibleVariables();
                    List<LocalVariable> locals = visible.subList(0, Math.min(visible.size(), MAX_FIELDS));
                    if (visible.size() > locals.size()) truncated = true;
                    var values = frame.getValues(locals);
                    for (var v : locals) {
                        if (full()) break;
                        vars.put(v.name(), capture(values.get(v), v.typeName()));
                    }
                    vars.putAll(shared.computeIfAbsent(loc.declaringType(), this::staticFields));
                } catch (AbsentInformationException | NativeMethodException missing) {
                    vars.put("调试信息", new Variable("", "无法读取本地变量", 0));
                }
            }
            frames.add(new Frame(method, loc.lineNumber(), vars));
        }
        while (!queue.isEmpty() && objects.size() < MAX_OBJECTS && !full()) {
            ObjectReference ref = queue.removeFirst();
            try {
                objects.put(ref.uniqueID(), inspect(ref));
            } catch (ObjectCollectedException | ClassNotPreparedException | IllegalArgumentException ex) {
                truncated = true;
            }
        }
        if (!queue.isEmpty()) truncated = true;
        return new DebugSnapshot(number, cause, reason, thread.name(), depth, frames, objects,
                job.stdout(), job.stderr(), truncated);
    }

    private Map<String,Variable> staticFields(ReferenceType owner) {
        var fields = owner.fields().stream().filter(f -> f.isStatic() && !f.isSynthetic()).toList();
        if (fields.isEmpty() || full()) return Map.of();
        if (fields.size() > MAX_FIELDS) truncated = true;
        var shown = fields.subList(0, Math.min(MAX_FIELDS, fields.size()));
        var values = owner.getValues(shown);
        Map<String,Variable> result = new LinkedHashMap<>();
        for (Field field : shown) {
            if (full()) break;
            String name = simpleType(owner.name()) + "." + field.name();
            result.put(name, capture(values.get(field), field.typeName()));
        }
        return result;
    }

    private boolean full() {
        boolean limit = remaining <= 0 || System.nanoTime() > deadline;
        if (limit) truncated = true;
        return limit;
    }

    private Variable capture(Value value, String type) {
        if (full()) return new Variable(simpleType(type), "…", 0);
        remaining--;
        if (value == null) return new Variable(simpleType(type), "null", 0);
        if (value instanceof PrimitiveValue p) {
            String text = p instanceof CharValue c ? "'" + escape(Character.toString(c.value())) + "'" : p.toString();
            return new Variable(p.type().name(), text, 0);
        }
        if (!(value instanceof ObjectReference object)) return new Variable(type, value.type().name(), 0);
        long id = object.uniqueID();
        Variable known = references.get(id);
        if (known != null) return known;
        String name = object.referenceType().name();
        String shortName = simpleType(name);
        String label = shortName;
        if (value instanceof ArrayReference a) {
            int pos = shortName.indexOf("[]");
            label = pos < 0 ? shortName : shortName.substring(0, pos) + "[" + a.length() + "]" + shortName.substring(pos + 2);
        } else if (object instanceof StringReference str) {
            StringDisplay display = readString(str);
            String text = display.prefix();
            label = "\"" + escape(text) + "\"";
            var characters = text.chars().limit(MAX_ITEMS).mapToObj(c ->
                    new Variable("char", escape(Character.toString((char)c)), 0)).toList();
            if (text.length() > MAX_ITEMS) truncated = true;
            if (objects.size() < MAX_OBJECTS) {
                objects.put(id, new ObjectView(id, shortName, Kind.STRING, display.length(), Map.of(), characters, List.of()));
            } else truncated = true;
        } else if (BOXED.contains(name)) {
            Value wrapped = field(object, "value");
            if (wrapped instanceof PrimitiveValue p) label = p.toString();
        }
        var result = new Variable(shortName, label, id);
        references.put(id, result);
        if (!(object instanceof StringReference) && !BOXED.contains(name)) {
            if (queue.size() + objects.size() < MAX_OBJECTS) queue.add(object);
            else truncated = true;
        }
        return result;
    }

    private record StringDisplay(String prefix, int length) {}

    private StringDisplay readString(StringReference s) {
        // Avoid transferring a huge String over JDWP. JDK 21 normally uses compact byte arrays.
        Value bytes = field(s, "value");
        if (bytes instanceof ArrayReference buffer && buffer.length() > MAX_STRING * 2) {
            truncated = true;
            int width = integer(s, "coder") == 1 ? 2 : 1;
            int limit = Math.min(MAX_STRING * width, buffer.length());
            var slice = buffer.getValues(0, limit);
            StringBuilder display = new StringBuilder();
            for (int i = 0; i + width <= limit; i += width) {
                int unit = ((PrimitiveValue)slice.get(i)).intValue() & 0xff;
                if (width == 2) {
                    int next = ((PrimitiveValue)slice.get(i + 1)).intValue() & 0xff;
                    unit = java.nio.ByteOrder.nativeOrder() == java.nio.ByteOrder.LITTLE_ENDIAN
                            ? unit | (next << 8) : (unit << 8) | next;
                }
                display.append((char)unit);
            }
            return new StringDisplay(display.append('…').toString(), buffer.length() / width);
        }
        String raw = s.value();
        if (raw.length() <= MAX_STRING) return new StringDisplay(raw, raw.length());
        truncated = true;
        return new StringDisplay(raw.substring(0, MAX_STRING) + "…", raw.length());
    }
    private static String escape(String s) {
        return s.replace("\\", "\\\\").replace("\r", "\\r").replace("\n", "\\n")
                .replace("\t", "\\t").replace("\0", "\\0");
    }

    private ObjectView inspect(ObjectReference o) {
        String name = o.referenceType().name();
        if (o instanceof ArrayReference array) return sequence(o, Kind.ARRAY, array, 0, array.length());
        if (name.equals("java.util.ArrayList") || name.equals("java.util.Vector") || name.equals("java.util.Stack")) {
            if (field(o, "elementData") instanceof ArrayReference arr) {
                int size = integer(o, name.equals("java.util.ArrayList") ? "size" : "elementCount");
                return sequence(o, name.endsWith("Stack") ? Kind.STACK : Kind.COLLECTION, arr, 0, size);
            }
        } else if (name.equals("java.util.Arrays$ArrayList") || name.equals("java.util.ImmutableCollections$ListN")) {
            if (field(o, name.contains("Arrays$") ? "a" : "elements") instanceof ArrayReference arr)
                return sequence(o, Kind.COLLECTION, arr, 0, arr.length());
        } else if (name.equals("java.util.ImmutableCollections$List12")) {
            Value first = field(o, "e0"), second = field(o, "e1");
            var items = new ArrayList<Variable>();
            items.add(capture(first, "Object"));
            if (second instanceof ObjectReference r && !r.referenceType().name().equals("java.lang.Object"))
                items.add(capture(second, "Object"));
            return new ObjectView(o.uniqueID(), simpleType(name), Kind.COLLECTION, items.size(), Map.of(), items, List.of());
        } else if (name.equals("java.util.ArrayDeque")) {
            if (field(o, "elements") instanceof ArrayReference arr) {
                int head = integer(o, "head"), tail = integer(o, "tail");
                int size = arr.length() == 0 ? 0 : Math.floorMod(tail - head, arr.length());
                return sequence(o, Kind.QUEUE, arr, head, size);
            }
        } else if (name.equals("java.util.PriorityQueue")) {
            if (field(o, "queue") instanceof ArrayReference arr)
                return sequence(o, Kind.HEAP, arr, 0, integer(o, "size"));
        } else if (name.equals("java.util.LinkedList")) {
            int size = integer(o, "size");
            List<Variable> items = new ArrayList<>();
            Value node = field(o, "first");
            while (node instanceof ObjectReference r && items.size() < Math.min(MAX_ITEMS, size) && !full()) {
                items.add(capture(field(r, "item"), "Object"));
                node = field(r, "next");
            }
            if (size > items.size()) truncated = true;
            return new ObjectView(o.uniqueID(), simpleType(name), Kind.COLLECTION, size, Map.of(), items, List.of());
        } else if (name.equals("java.util.HashMap") || name.equals("java.util.LinkedHashMap")) {
            return map(o, o, false);
        } else if (name.equals("java.util.HashSet") || name.equals("java.util.LinkedHashSet")) {
            if (field(o, "map") instanceof ObjectReference ref) return map(o, ref, true);
        }
        // Keep I/O helpers inspectable without traversing their buffers or JVM implementation graphs.
        boolean io = name.startsWith("java.io.") || name.startsWith("java.nio.")
                || name.equals("java.util.Scanner") || name.equals("java.util.StringTokenizer");
        List<Field> all = o.referenceType().allFields().stream().filter(f -> !f.isStatic() && !f.isSynthetic()).toList();
        if (all.size() > MAX_FIELDS) truncated = true;
        List<Field> shown = all.subList(0, Math.min(all.size(), MAX_FIELDS));
        Map<Field, Value> values = o.getValues(shown);
        Map<String, Variable> fields = new LinkedHashMap<>();
        for (Field f : shown) {
            if (full()) break;
            String fieldName = fields.containsKey(f.name()) ? simpleType(f.declaringType().name()) + "." + f.name() : f.name();
            Value raw = values.get(f);
            if (io && raw instanceof ObjectReference ref) {
                remaining--;
                String type = simpleType(ref.referenceType().name());
                fields.put(fieldName, new Variable(type, type, ref.uniqueID()));
            } else fields.put(fieldName, capture(raw, f.typeName()));
        }
        boolean tree = fields.containsKey("left") && fields.containsKey("right")
                && (fields.containsKey("val") || fields.containsKey("value") || fields.containsKey("data"));
        boolean list = fields.containsKey("next")
                && (fields.containsKey("val") || fields.containsKey("value") || fields.containsKey("data"));
        Kind kind = tree ? Kind.TREE_NODE : list ? Kind.LIST_NODE : io ? Kind.IO : Kind.OBJECT;
        return new ObjectView(o.uniqueID(), simpleType(name), kind, all.size(), fields, List.of(), List.of());
    }

    private ObjectView sequence(ObjectReference owner, Kind kind, ArrayReference data, int head, int size) {
        int count = Math.min(Math.min(MAX_ITEMS, size), data.length());
        List<Variable> items = new ArrayList<>();
        if (count > 0) {
            int first = Math.min(data.length() - head, count);
            var raw = new ArrayList<>(data.getValues(head, first));
            if (first < count) raw.addAll(data.getValues(0, count - first));
            String component = ((ArrayType)data.referenceType()).componentTypeName();
            for (var value : raw) {
                if (full()) break;
                items.add(capture(value, component));
            }
        }
        if (size > items.size()) truncated = true;
        return new ObjectView(owner.uniqueID(), simpleType(owner.referenceType().name()), kind, size, Map.of(), items, List.of());
    }

    private ObjectView map(ObjectReference owner, ObjectReference map, boolean keysOnly) {
        var entries = new ArrayList<Entry>();
        var seen = new HashSet<Long>();
        int size = integer(map, "size");
        if (map.referenceType().name().equals("java.util.LinkedHashMap")) {
            collectChain(field(map, "head"), "after", entries, seen, keysOnly);
        } else if (field(map, "table") instanceof ArrayReference table) {
            int n = Math.min(4096, table.length());
            for (Value item : table.getValues(0, n)) {
                if (entries.size() >= MAX_ITEMS || full()) break;
                collectChain(item, "next", entries, seen, keysOnly);
            }
        }
        if (size > entries.size()) truncated = true;
        return new ObjectView(owner.uniqueID(), simpleType(owner.referenceType().name()), keysOnly ? Kind.SET : Kind.MAP,
                size, Map.of(), List.of(), entries);
    }

    private void collectChain(Value v, String link, List<Entry> result, Set<Long> seen, boolean keysOnly) {
        while (v instanceof ObjectReference entry && seen.add(entry.uniqueID()) && result.size() < MAX_ITEMS && !full()) {
            Variable key = capture(field(entry, "key"), "Object");
            Variable value = keysOnly ? null : capture(field(entry, "value"), "Object");
            result.add(new Entry(key, value));
            v = field(entry, link);
        }
    }

    private static Value field(ObjectReference o, String name) {
        Field f = o.referenceType().fieldByName(name);
        return f == null || f.isStatic() ? null : o.getValue(f);
    }

    private static int integer(ObjectReference o, String name) {
        Value value = field(o, name);
        return value instanceof PrimitiveValue number ? number.intValue() : 0;
    }
}
