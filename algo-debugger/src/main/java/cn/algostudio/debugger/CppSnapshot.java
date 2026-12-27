package cn.algostudio.debugger;

import java.io.*;
import java.nio.charset.StandardCharsets;
import java.util.*;

import static cn.algostudio.debugger.DebugSnapshot.*;

/** Bounded binary payload from the bundled GDB extension. No expressions or native pointers are evaluated in Java. */
final class CppSnapshot {
    private final DataInputStream input;

    CppSnapshot(byte[] data) { input = new DataInputStream(new ByteArrayInputStream(data)); }

    DebugSnapshot read(int number, Cause cause, String reason, CppRun job) throws IOException {
        if (input.readInt() != 1) throw new IOException("GDB 快照版本不匹配。");
        int depth = count(1_000_000);
        boolean truncated = input.readBoolean();
        String thread = text();
        List<Frame> frames = new ArrayList<>();
        for (int n = count(32); n > 0; n--) frames.add(new Frame(text(), count(1_000_000), fields()));
        Map<Long, ObjectView> objects = new LinkedHashMap<>();
        for (int n = count(96); n > 0; n--) {
            long id = input.readLong();
            String type = text();
            Kind kind = Kind.valueOf(text());
            int total = count(Integer.MAX_VALUE);
            var fields = fields();
            List<Variable> items = new ArrayList<>();
            for (int i = count(96); i > 0; i--) items.add(variable());
            List<Entry> entries = new ArrayList<>();
            for (int i = count(96); i > 0; i--) {
                Variable key = variable();
                entries.add(new Entry(key, input.readBoolean() ? variable() : null));
            }
            objects.put(id, new ObjectView(id, type, kind, total, fields, items, entries));
        }
        if (input.available() != 0) throw new IOException("GDB 快照未完整解析。");
        job.drain();
        return new DebugSnapshot(number, cause, reason, thread, depth, frames, objects, job.stdout(), job.stderr(), truncated);
    }

    private int count(int bound) throws IOException {
        int value = input.readInt();
        if (value < 0 || value > bound) throw new IOException("GDB 快照字段越界。");
        return value;
    }

    private String text() throws IOException {
        byte[] bytes = new byte[count(8192)];
        input.readFully(bytes);
        return new String(bytes, StandardCharsets.UTF_8);
    }

    private Map<String,Variable> fields() throws IOException {
        Map<String,Variable> result = new LinkedHashMap<>();
        for (int n = count(64); n > 0; n--) result.put(text(), variable());
        return result;
    }

    private Variable variable() throws IOException {
        return new Variable(text(), text(), input.readLong());
    }
}
