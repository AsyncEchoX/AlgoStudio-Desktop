package cn.algostudio.library;

import cn.algostudio.core.*;
import cn.algostudio.core.Board.*;

import java.util.*;
import java.util.stream.Collectors;
import java.util.stream.IntStream;

import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.*;

/** Compare the command boundaries, structural mutations and lookup values as well as the final text. */
class HeapHashEditorTest {
    private static Trace run(String id, String input) throws Exception {
        Trace h = Catalog.get(id).algorithm().run(input);
        assertEquals(Op.START, h.at(0).op());
        assertEquals(Op.OUTPUT, h.last().op());
        assertTrue(h.last().stack().isEmpty());
        return h;
    }

    private static int value(Random r) {
        return switch (r.nextInt(15)) {
            case 0 -> Integer.MIN_VALUE;
            case 1 -> Integer.MAX_VALUE;
            default -> r.nextInt(-6, 7);
        };
    }

    private static void checkHeap(Frame f, List<Integer> expected, boolean min) {
        Lane lane = f.board().lanes().get(1);
        assertEquals(Kind.HEAP, lane.kind());
        var a = lane.values().stream().map(Integer::valueOf).toList();
        assertEquals(expected, a.stream().sorted().toList());
        for (int j = 1; j < a.size(); j++) {
            int parent = a.get((j-1)/2);
            assertTrue(min ? parent <= a.get(j) : parent >= a.get(j), a.toString());
        }
    }

    @Test void commandSequencesPreserveHeapOrderAndMatchPriorityQueue() throws Exception {
        var rd = new Random(0x4815BEEF);
        for (int trial = 0; trial < 100; trial++) {
            boolean min = trial % 2 == 0;
            var pq = new PriorityQueue<Integer>(min ? Comparator.naturalOrder() : Comparator.reverseOrder());
            var out = new ArrayList<Integer>();
            var snapshots = new ArrayList<List<Integer>>();
            int[] a = IntStream.range(0, rd.nextInt(12)).map(i -> value(rd)).toArray();
            for (int x : a) pq.offer(x);
            var input = new StringJoiner("\n").add(Arrays.toString(a)).add(min ? "min" : "max");
            for (int j = 0; j < 20; j++) {
                snapshots.add(pq.stream().sorted().toList());
                int op = pq.isEmpty() ? 0 : rd.nextInt(8);
                switch (op) {
                    case 0, 1, 2, 3 -> {
                        int x = value(rd);
                        input.add("push " + x);
                        pq.offer(x);
                    }
                    case 4 -> { input.add("pop"); out.add(pq.remove()); }
                    case 5 -> { input.add("top"); out.add(pq.element()); }
                    case 6 -> input.add("build");
                    default -> {
                        input.add("drain");
                        while (!pq.isEmpty()) out.add(pq.remove());
                    }
                }
            }
            Trace h = run("heap-ops", input.toString());
            int command = 0;
            for (int i = 0; i < h.size(); i++) {
                Frame f = h.at(i);
                if (f.op() == Op.COMMAND) {
                    assertEquals(Integer.toString(command), f.vars().get("i"));
                    checkHeap(f, snapshots.get(command++), min);
                }
                if (f.op() == Op.SWAP) {
                    Lane after = f.board().lanes().get(1);
                    var old = new ArrayList<>(h.at(i-1).board().lanes().get(1).values());
                    Collections.swap(old, after.a(), after.b());
                    assertEquals(old, after.values());
                }
            }
            assertEquals(snapshots.size(), command);
            checkHeap(h.last(), pq.stream().sorted().toList(), min);
            assertEquals(out.toString(), h.result(), input.toString());
        }
    }

    @Test void buildingLeavesTheHeapAvailableAndLegacyTwoLineInputDrainsIt() throws Exception {
        Trace built = run("heap-ops", "5 2 8 1 7 3\nmin\nbuild");
        assertEquals("[]", built.result());
        checkHeap(built.last(), List.of(1,2,3,5,7,8), true);
        assertEquals("1", built.last().board().lanes().get(1).values().getFirst());
        Trace legacy = run("heap-ops", "5 2 8 1 7 3\nmin");
        assertEquals("[1, 2, 3, 5, 7, 8]", legacy.result());
        checkHeap(legacy.last(), List.of(), true);
    }

    private static String pairs(Map<Integer,Integer> model) {
        return model.entrySet().stream().sorted(Map.Entry.comparingByKey())
            .map(e -> List.of(e.getKey(),e.getValue())).toList().toString();
    }

    private static void checkBuckets(Frame f, Map<Integer,Integer> model) {
        List<String> heads = new ArrayList<>();
        for (int b = 0; b < 5; b++) {
            int bucket = b;
            String head = model.keySet().stream().filter(k -> Math.floorMod(k, 5) == bucket)
                .map(String::valueOf).findFirst().orElse("∅");
            heads.add(b + "=" + head);
        }
        assertEquals(heads, f.board().lanes().getFirst().values());
        var rows = f.board().lanes().get(1);
        assertEquals(Kind.HASH, rows.kind());
        assertEquals(model.size(), rows.values().size());
        assertEquals(new HashSet<>(model.entrySet().stream().map(Object::toString).toList()), new HashSet<>(rows.values()));
    }

    @Test void randomCollisionsUpdatesAndQueriesMatchLinkedHashMap() throws Exception {
        var rand = new Random(706);
        int[] keys = {Integer.MIN_VALUE, -8, -3, 2, 7, 12, Integer.MAX_VALUE, -1, 0, 10, 1, 6};
        for (int trial = 0; trial < 64; trial++) {
            Map<Integer,Integer> model = new LinkedHashMap<>();
            List<Map<Integer,Integer>> before = new ArrayList<>();
            List<String> responses = new ArrayList<>();
            var start = new StringJoiner(" ");
            for (int j = 0; j < trial%13; j++) {
                int key = keys[rand.nextInt(keys.length)], v = value(rand);
                start.add(Integer.toString(key)).add(Integer.toString(v));
                model.put(key, v);
            }
            var input = new StringJoiner("\n").add(start.length()==0 ? "-" : start.toString());
            for (int j = 0; j < 24; j++) {
                int key = keys[rand.nextInt(keys.length)], v = value(rand);
                before.add(new LinkedHashMap<>(model));
                Integer expected;
                switch (rand.nextInt(4)) {
                    case 0, 1 -> {
                        input.add("put " + key + " " + v);
                        model.put(key, v);
                        expected = v;
                    }
                    case 2 -> { input.add("get " + key); expected = model.get(key); }
                    default -> { input.add("remove " + key); expected = model.remove(key); }
                }
                responses.add(expected == null ? "未找到" : expected.toString());
            }
            Trace h = run("hash-editor", input.toString());
            int commands = 0, results = 0;
            for (int i = 0; i < h.size(); i++) {
                Frame f = h.at(i);
                if (f.op()==Op.COMMAND) checkBuckets(f,before.get(commands++));
                if (f.op()==Op.UPDATE_VARIABLE && f.vars().containsKey("result")) {
                    assertEquals(responses.get(results++), f.vars().get("result"));
                }
                if (f.op()==Op.UPDATE_EDGE && "remove".equals(f.vars().get("cmd"))) {
                    var graph = f.board().networks().getFirst();
                    int prev = graph.pointers().get("prev"), p = graph.pointers().get("p");
                    int next = graph.edges().stream().filter(e -> e.from()==p).findFirst().orElseThrow().to();
                    assertTrue(graph.edges().stream().anyMatch(e -> e.from()==prev && e.to()==next));
                    assertFalse(graph.edges().stream().anyMatch(e -> e.to()==p));
                    assertEquals(Op.DELETE, h.at(i+1).op());
                    assertFalse(h.at(i+1).board().networks().getFirst().nodes().stream().anyMatch(vx -> vx.id()==p));
                }
            }
            assertEquals(before.size(), commands);
            assertEquals(before.size(), results);
            checkBuckets(h.last(),model);
            assertEquals(pairs(model),h.result(),input.toString());
        }
    }

    @Test void maximumCollisionChainAndCommandCountFitTraceBudget() throws Exception {
        String initial = IntStream.range(0,64).mapToObj(i -> (5*i)+" "+i).collect(Collectors.joining(" "));
        Trace h = run("hash-editor", initial + "\nget -5".repeat(60));
        assertEquals("64", h.last().vars().get("size"));
        assertTrue(h.last().stats().comparisons() >= 64*60);
        var update = run("hash-editor", initial+"\nput 315 -1\nremove 0\nput -5 1");
        assertEquals("64", update.last().vars().get("size"));
        assertTrue(update.result().contains("[315, -1]"));
        assertThrows(IllegalArgumentException.class, () -> run("hash-editor",initial+"\nput -5 1"));
        String full = IntStream.range(0,128).mapToObj(String::valueOf).collect(Collectors.joining(" "));
        assertThrows(IllegalArgumentException.class, () -> run("heap-ops",full+"\nmin\npush 6"));
        assertEquals("[127, 129]", run("heap-ops",full+"\nmax\npop\npush 129\ntop").result());
    }

    @Test void invalidCommandsAreRejectedAtTheirOwnInputBoundary() {
        for (String cmd : List.of("pop","top","build 0","push","push 3x","take","drain 1")) {
            assertThrows(IllegalArgumentException.class, () -> run("heap-ops","[]\nmin\n"+cmd));
        }
        for (String input : List.of("5","-\nput 1","-\nget 2 3","-\nget -2147483649","-\nremove x","-\nclear")) {
            assertThrows(IllegalArgumentException.class, () -> run("hash-editor",input));
        }
    }
}
