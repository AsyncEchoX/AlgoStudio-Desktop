package cn.algostudio.library;

import cn.algostudio.core.*;
import java.util.*;
import java.util.stream.Stream;
import org.junit.jupiter.api.*;
import static org.junit.jupiter.api.Assertions.*;

class RandomInputsTest {
    @TestFactory Stream<DynamicTest> randomExercisesRunThroughTheRealLesson() {
        return Catalog.all().stream().map(l -> DynamicTest.dynamicTest(l.id(), () -> verify(l)));
    }

    private static void verify(Lesson lesson) {
        String id = lesson.id();
        long seed = 20261226L + id.hashCode();
        Random source = new Random(seed);
        Random replay = new Random(seed);
        Set<String> generated = new HashSet<>();
        for (int i = 0; i < 32; i++) {
            String sample = RandomInputs.generate(id, source);
            assertEquals(sample, RandomInputs.generate(id, replay));
            assertFalse(sample.isBlank());
            generated.add(sample);
            if (i >= 8) continue;
            String context = id + " " + sample.replace('\n', '|');
            Trace h = assertDoesNotThrow(() -> lesson.algorithm().run(sample), context);
            assertTrue(h.size() >= 2, context);
            assertEquals(Op.OUTPUT, h.last().op(), context);
            assertTrue(h.last().stack().isEmpty(), context);
            assertNotNull(h.result(), context);
            if (id.equals("hash-editor")) assertEquals(hashTableResult(sample), h.result(), context);
            else if (id.endsWith("-editor")) assertEquals(editorResult(sample), h.result(), context);
        }
        assertTrue(generated.size() >= 3, id + " 生成输入缺少变化");
    }

    private static String hashTableResult(String script) {
        Map<Integer,Integer> values = new TreeMap<>();
        String[] lines = script.split("\n");
        if (!lines[0].equals("-")) {
            String[] pairs = lines[0].split(" ");
            for (int i = 0; i < pairs.length; i += 2) {
                values.put(Integer.valueOf(pairs[i]), Integer.valueOf(pairs[i + 1]));
            }
        }
        for (int i = 1; i < lines.length; i++) {
            String[] op = lines[i].split(" ");
            int key = Integer.parseInt(op[1]);
            if (op[0].equals("put")) values.put(key, Integer.valueOf(op[2]));
            if (op[0].equals("remove")) values.remove(key);
        }
        return values.entrySet().stream().map(e -> List.of(e.getKey(), e.getValue())).toList().toString();
    }

    /** Run the same command stream against an ordinary list to check both endpoint conventions. */
    private static String editorResult(String script) {
        String[] lines = script.split("\n");
        List<Integer> model = new ArrayList<>();
        if (!lines[0].equals("-")) {
            for (String field : lines[0].split(" ")) model.add(Integer.parseInt(field));
        }
        for (int i = 1; i < lines.length; i++) {
            String[] cmd = lines[i].split(" ");
            switch (cmd[0]) {
                case "head", "first" -> model.addFirst(Integer.parseInt(cmd[1]));
                case "tail", "last", "push", "offer" -> model.addLast(Integer.parseInt(cmd[1]));
                case "pop", "poplast" -> model.removeLast();
                case "poll", "popfirst" -> model.removeFirst();
                case "insert" -> model.add(Integer.parseInt(cmd[1]), Integer.parseInt(cmd[2]));
                case "remove" -> model.remove(Integer.parseInt(cmd[1]));
                case "reverse" -> Collections.reverse(model);
                case "top", "back", "peek", "front", "find" -> { /* query only */ }
                default -> fail("未识别的指令 " + lines[i]);
            }
        }
        return model.toString();
    }

    @Test void sameSeedProducesCompatibleComparisonInputs() throws Exception {
        List<List<String>> groups = List.of(
            List.of("dfs", "bfs"), List.of("rob", "rob-memo", "rob-rec", "rob-opt"),
            List.of("kth-largest", "kth-largest-heap"), List.of("window-max", "window-slow"),
            List.of("quick", "bubble", "heap-sort", "merge", "insertion", "selection"),
            List.of("linear", "binary", "lower", "upper", "range-search"),
            List.of("avl", "bst", "red-black"), List.of("prim", "kruskal"),
            List.of("fenwick", "segment-tree"), List.of("courses", "topological"));
        for (List<String> group : groups) {
            String sample = RandomInputs.generate(group.getFirst(), new Random(77));
            for (String id : group) {
                assertEquals(sample, RandomInputs.generate(id, new Random(77)), id);
                assertEquals(Op.OUTPUT, Catalog.get(id).algorithm().run(sample).last().op());
            }
        }
    }

    @Test void editorCommandsRespectSizeAndIndexBounds() {
        Set<String> listOps = Set.of("head", "tail", "insert", "remove", "find", "reverse");
        for (String id : List.of("array-editor", "list-editor", "double-editor", "ring-editor",
                "stack-editor", "queue-editor", "deque-editor")) {
            Set<String> valid = switch (id) {
                case "stack-editor" -> Set.of("push", "top", "pop");
                case "queue-editor" -> Set.of("offer", "peek", "poll");
                case "deque-editor" -> Set.of("first", "last", "front", "back", "popfirst", "poplast");
                default -> listOps;
            };
            Set<String> operations = new HashSet<>();
            boolean empty = false;
            Random random = new Random(21);
            for (int trial = 0; trial < 100; trial++) {
                String[] rows = RandomInputs.generate(id, random).split("\n");
                int size = rows[0].equals("-") ? 0 : rows[0].split(" ").length;
                empty |= size == 0;
                assertTrue(rows.length > 1 && rows.length <= 61);
                for (int i = 1; i < rows.length; i++) {
                    String[] cmd = rows[i].split(" ");
                    assertTrue(valid.contains(cmd[0]), rows[i]);
                    operations.add(cmd[0]);
                    for (int j = 1; j < cmd.length; j++) Integer.parseInt(cmd[j]);
                    switch (cmd[0]) {
                        case "insert", "remove" -> {
                            boolean insert = cmd[0].equals("insert");
                            assertEquals(insert ? 3 : 2, cmd.length);
                            int at = Integer.parseInt(cmd[1]);
                            assertTrue(at >= 0 && at <= (insert ? size : size-1));
                            size += insert ? 1 : -1;
                        }
                        case "head", "tail", "push", "offer", "first", "last" -> {
                            assertEquals(2, cmd.length);
                            size++;
                        }
                        case "find" -> assertEquals(2, cmd.length);
                        case "reverse" -> assertEquals(1, cmd.length);
                        default -> {
                            assertEquals(1, cmd.length);
                            assertTrue(size > 0, id + " " + rows[i]);
                            if (cmd[0].startsWith("pop") || cmd[0].equals("poll")) size--;
                        }
                    }
                    assertTrue(size >= 0 && size <= 64);
                }
            }
            assertTrue(empty, id);
            assertEquals(valid, operations, id);
        }
    }

    @Test void unknownCourseHasNoFallbackInput() {
        assertThrows(IllegalArgumentException.class,
            () -> RandomInputs.generate("does-not-exist", new Random(4)));
        assertThrows(IllegalArgumentException.class,
            () -> RandomInputs.generate(null, new Random(4)));
    }
}
