package cn.algostudio.library;

import cn.algostudio.core.*;
import cn.algostudio.core.Board.*;
import org.junit.jupiter.api.Test;
import java.util.*;
import java.util.stream.*;
import static org.junit.jupiter.api.Assertions.*;

/** Reconstruct the live tree from the animation after every command, including rotations and deletions. */
final class AdvancedBalanceTest {
    private record Height(int nodes, int black) {}
    private static final class Check {
        final Map<Integer,Vertex> nodes = new HashMap<>();
        final Map<Integer,Integer> left = new HashMap<>(), right = new HashMap<>();
        final Set<Integer> seen = new HashSet<>();
        final List<Integer> keys = new ArrayList<>();
        final String id;

        Check(Network net,String id,SortedSet<Integer> expected) {
            this.id=id;
            for(Vertex v:net.nodes())assertNull(nodes.put(v.id(),v));
            Set<Integer> roots = new HashSet<>(nodes.keySet());
            for (Edge e:net.edges()) {
                assertTrue(nodes.containsKey(e.from())); assertTrue(nodes.containsKey(e.to()));
                assertTrue(roots.remove(e.to()),"子节点不能有两个父节点");
                assertNull((e.label().equals("L") ? left : right).put(e.from(),e.to()));
            }
            if (!expected.isEmpty()) {
                assertEquals(1, roots.size(),"必须恰有一个根");
                int root=roots.iterator().next();
                if (id.equals("red-black")) assertEquals(Mark.BLACK,nodes.get(root).mark(),"根必须是黑色");
                visit(root,false);
            }
            assertEquals(nodes.size(),seen.size());
            assertEquals(new ArrayList<>(expected),keys);
        }

        Height visit(Integer p,boolean parentRed) {
            if(p==null)return new Height(0,0);
            assertTrue(seen.add(p),"结构不应成环");
            Vertex v=nodes.get(p);
            boolean red=v.mark()==Mark.RED;
            if(id.equals("red-black")) {
                assertTrue(red||v.mark()==Mark.BLACK);
                assertFalse(parentRed&&red,"不能连续红");
                if(right.containsKey(p))assertNotEquals(Mark.RED,nodes.get(right.get(p)).mark(),"红链接只能向左倾斜");
            }
            var a=visit(left.get(p),red);
            String[] label=v.label().split(" · ");
            keys.add(Integer.parseInt(label[0]));
            var b=visit(right.get(p),red);
            int h=1+Math.max(a.nodes,b.nodes);
            if(id.equals("avl")) {
                assertTrue(Math.abs(a.nodes-b.nodes)<=1,"AVL 高差");
                assertEquals(h,Integer.parseInt(label[1]),"节点的缓存高度");
            }
            if(id.equals("red-black"))assertEquals(a.black,b.black,"左右黑高应相同");
            return new Height(h,a.black+(red?0:1));
        }
    }

    private static void evaluate(String id,List<int[]> ops) throws Exception {
        var expected = new TreeSet<Integer>();
        List<Integer> reads = new ArrayList<>();
        String input=ops.stream().map(op->op[0]+" "+op[1]).collect(Collectors.joining(";"));
        Trace tr;
        try { tr=Catalog.get(id).algorithm().run(input); }
        catch(Exception error){throw new AssertionError(id+" "+input,error);}
        int done=0;
        for (int j=0; j<tr.size(); ++j) {
            var f=tr.at(j);
            if(f.op()!=Op.EXIT_LOOP)continue;
            int[] op=ops.get(done++);
            switch(op[0]) {
                case 1-> expected.add(op[1]);
                case 0-> reads.add(expected.contains(op[1])?1:0);
                case -1-> expected.remove(op[1]);
                default-> throw new AssertionError();
            }
            try {
                new Check(f.board().networks().getFirst(),id,expected);
                assertEquals(reads.toString(),f.board().lanes().getFirst().values().toString());
            } catch(AssertionError e) { throw new AssertionError(id+" command "+done+" in "+input,e); }
        }
        assertEquals(ops.size(),done);
        assertEquals(List.of(reads,new ArrayList<>(expected)).toString(),tr.result());
        assertTrue(tr.last().stack().isEmpty());
    }

    @Test void mixedInsertionSearchDeletionMatchesTreeSetAndMaintainsStructure() throws Exception {
        Random rd=new Random(37001);
        for(int trial=0;trial<82;trial++) {
            List<int[]> ops=new ArrayList<>();
            for(int i=0;i<29;i++)ops.add(new int[]{i<8?1:rd.nextInt(-1,2),rd.nextInt(-8,9)});
            for(String id:List.of("bst","avl","red-black")) evaluate(id,ops);
        }
    }

    @Test void deletionToEmptyInSeveralOrders() throws Exception {
        Random rd=new Random(37500);
        for(int trial=0;trial<36;trial++) {
            var keys=IntStream.range(-8,9).boxed().collect(Collectors.toCollection(ArrayList::new));
            List<int[]> ops=new ArrayList<>();
            if(trial%3==0) Collections.shuffle(keys,rd);
            if(trial%3==1) Collections.reverse(keys);
            for(int k:keys)ops.add(new int[]{1,k});
            Collections.shuffle(keys,rd);
            for(int k:keys)ops.add(new int[]{-1,k});
            evaluate("avl",ops);
            evaluate("red-black",ops);
        }
    }
}
