package cn.algostudio.library;

import cn.algostudio.core.*;
import cn.algostudio.core.Board.*;
import org.junit.jupiter.api.Test;
import java.util.*;
import java.util.stream.Collectors;
import static org.junit.jupiter.api.Assertions.*;

/** Check every command boundary against a separate vector of stable element identities. */
final class LinkedEditorTest {
    private static final List<String> EDITORS = List.of("list-editor", "double-editor", "ring-editor");
    private record Item(int id, int value) {}
    private record State(List<Item> items, int lastFound) {}
    private record Link(int a, int b, String kind) {}

    private static List<Integer> values(List<Item> sequence) {
        return sequence.stream().map(Item::value).toList();
    }

    private static void check(Frame frame, State expected, String id) {
        boolean ring = id.equals("ring-editor"), dual = id.equals("double-editor");
        String at = id + "  步骤 " + frame.number();
        Network network = frame.board().networks().getFirst();
        assertEquals(Shape.LIST, network.shape());
        assertEquals(String.valueOf(expected.items.size()), frame.vars().get("size"), at);
        assertEquals(String.valueOf(expected.lastFound), frame.vars().get("lastFound"), at);
        var vertices = new LinkedHashMap<Integer,String>();
        var links = new HashSet<Link>();
        int prev = 0;
        vertices.put(0,"dummy");
        for (var item : expected.items) {
            vertices.put(item.id, String.valueOf(item.value));
            links.add(new Link(prev,item.id,"next"));
            if (dual) links.add(new Link(item.id,prev,"prev"));
            prev = item.id;
        }
        links.add(new Link(prev,dual ? 1 : ring ? 0 : -1,"next"));
        if (dual) { vertices.put(1,"tail"); links.add(new Link(1,prev,"prev")); }
        else if (!ring) vertices.put(-1,"null");
        assertEquals(vertices.size(),network.nodes().size(),at);
        for (Vertex v : network.nodes()) assertEquals(vertices.get(v.id()),v.label(),at);
        assertEquals(new ArrayList<>(vertices.keySet()), network.nodes().stream().map(Vertex::id).toList(),at);
        assertEquals(links.size(),network.edges().size(),at);
        for (Edge e : network.edges()) {
            assertTrue(e.directed(),at);
            assertTrue(links.remove(new Link(e.from(),e.to(),e.label())),at);
        }
        assertTrue(links.isEmpty(),at);
    }

    @Test void mixedCommandsPreserveOrderIdentityAndBothDirections() throws Exception {
        for (String id : EDITORS) {
            Random random = new Random(20261227);
            for (int trial=0; trial<42; trial++) {
                int nextId = id.equals("double-editor") ? 2 : 1;
                int count = random.nextInt(9);
                List<Item> data = new ArrayList<>();
                for (int i=0;i<count;i++) data.add(new Item(nextId++,random.nextInt(7)-3));
                StringBuilder input = new StringBuilder(data.isEmpty() ? "-" : values(data).toString());
                List<State> states = new ArrayList<>();
                int lastFound = -1;
                for (int j=0;j<24;j++) {
                    states.add(new State(List.copyOf(data),lastFound));
                    int value = random.nextInt(7)-3;
                    input.append('\n');
                    switch (random.nextInt(6)) {
                        case 0 -> { input.append("head ").append(value); data.addFirst(new Item(nextId++,value)); }
                        case 1 -> { input.append("tail ").append(value); data.add(new Item(nextId++,value)); }
                        case 2 -> {
                            int pos = random.nextInt(data.size()+1);
                            input.append("insert ").append(pos).append(' ').append(value);
                            data.add(pos,new Item(nextId++,value));
                        }
                        case 3 -> {
                            if (data.isEmpty()) { input.append("reverse"); break; }
                            int pos = random.nextInt(data.size());
                            input.append("remove ").append(pos);
                            data.remove(pos);
                        }
                        case 4 -> { input.append("find ").append(value); lastFound=values(data).indexOf(value); }
                        default -> { input.append("reverse"); Collections.reverse(data); }
                    }
                }
                Trace trace = Catalog.get(id).algorithm().run(input.toString());
                int seen = 0;
                for (int i=0;i<trace.size();i++) {
                    Frame f = trace.at(i);
                    if (f.op() == Op.COMMAND) check(f,states.get(seen++),id);
                    assertEquals(String.valueOf(seen), f.vars().get("操作序号"),id+"  步骤 "+f.number());
                }
                assertEquals(states.size(),seen);
                check(trace.last(),new State(data,lastFound),id);
                assertEquals(values(data).toString(),trace.result());
                assertTrue(trace.last().stack().isEmpty());
            }
        }
    }

    @Test void insertAndUnlinkHaveDistinctIntermediateFrames() throws Exception {
        for (String id : EDITORS) {
            Trace trace = Catalog.get(id).algorithm().run("1 2\ninsert 1 9\nremove 1");
            int fresh = -1, original = -1, updates = 0, phase = 0;
            boolean staged = false, linkedRight = false, connected = false, bypassed = false, detached = false;
            for (int i=0; i<trace.size(); i++) {
                Frame f = trace.at(i);
                if (f.op() == Op.COMMAND) phase++;
                if (phase == 0) continue;
                var graph = f.board().networks().getFirst();
                Map<Integer,Integer> next = graph.edges().stream().filter(e -> e.label().equals("next"))
                        .collect(Collectors.toMap(Edge::from, Edge::to));
                int left = next.get(0);
                if (original < 0) original = next.get(left);
                if (f.op() == Op.INSERT) fresh = graph.pointers().get("node");
                if (f.op() == Op.UPDATE_EDGE) updates++;
                if (fresh == -1 || !next.containsKey(fresh)) continue;
                if (phase == 1) {
                    staged |= next.get(left) == original && next.get(fresh) == -1;
                    linkedRight |= staged && next.get(left) == original && next.get(fresh) == original;
                    connected |= linkedRight && next.get(left) == fresh && next.get(fresh) == original;
                } else {
                    bypassed |= connected && next.get(left) == original && next.get(fresh) == original;
                    detached |= bypassed && next.get(left) == original && next.get(fresh) == -1;
                }
            }
            assertTrue(detached,id);
            assertEquals(id.equals("double-editor") ? 8 : 4,updates);
            assertEquals("[1, 2]",trace.result());
        }
    }

    @Test void boundariesAndChineseErrors() throws Exception {
        String full = String.join(" ", Collections.nCopies(64, "0"));
        for (String id : EDITORS) {
            var algorithm = Catalog.get(id).algorithm();
            assertEquals("[]",algorithm.run("-\n\n").result());
            assertEquals("[-2147483648, 2147483647]",algorithm.run("[]\nhead -2147483648\ntail 2147483647").result());
            assertEquals(Collections.nCopies(64,0).toString(),algorithm.run(full+"\nreverse").result());
            assertEquals("[4]",algorithm.run("4\n" + "reverse\n".repeat(60)).result());
            for (String input : List.of("1\ninsert -1 1","1\ninsert 2 1","-\nremove 0","1\nremove 1",
                    "-\nfind x","1\nreverse 0","1\ninsert 2","-\nfoo 2","1\nhead 2147483648",full+"\ntail 7")) {
                var error = assertThrows(IllegalArgumentException.class,()->algorithm.run(input));
                assertTrue(error.getMessage().contains("第 1 条操作"),error.getMessage());
            }
            assertThrows(IllegalArgumentException.class,()->algorithm.run(full+" 1"));
            assertThrows(IllegalArgumentException.class,()->algorithm.run("-\n"+"reverse\n".repeat(61)));
        }
    }
}
