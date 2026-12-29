package cn.algostudio.library;

import cn.algostudio.core.*;
import cn.algostudio.core.Board.*;
import java.util.*;
import java.util.stream.*;
import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.*;

final class TreeLessonsTest {
    @Test void repeatedTreeTracesKeepTheirNodeOrder() throws Exception {
        // Each playback creates new node identities. Their allocation order must not change the board.
        for (String id : List.of("ct875-stack", "ct886-parents", "ct887-set",
                "ct888-merge", "ct888-votes", "ct1009-parents",
                "ct1160-levels", "ct1160-recursive")) {
            Lesson lesson = Catalog.get(id);
            for (var example : lesson.examples()) {
                Trace initial = lesson.algorithm().run(example.input());
                for (int repeat = 0; repeat < 3; repeat++) {
                    Trace replay = lesson.algorithm().run(example.input());
                    assertEquals(initial.size(), replay.size(), id);
                    for (int i = 0; i < initial.size(); i++) {
                        Frame a = initial.at(i), b = replay.at(i);
                        String point = id + " step " + (i + 1);
                        assertEquals(a.line(), b.line(), point);
                        assertEquals(a.board(), b.board(), point);
                        assertEquals(a.vars(), b.vars(), point);
                        assertEquals(a.stats(), b.stats(), point);
                    }
                }
            }
        }
    }

    /** The reference uses complete-tree indices, independent of the lessons' node classes. */
    private static final class Sample {
        final SortedMap<Integer,Integer> keys = new TreeMap<>();
        Sample(Random rd, boolean unique) {
            List<Integer> bag = IntStream.range(-15,16).boxed().collect(Collectors.toCollection(ArrayList::new));
            Collections.shuffle(bag, rd);
            for (int i=1; i<32; ++i) {
                if (i==1 || keys.containsKey(i/2) && rd.nextInt(5)<3)
                    keys.put(i, unique ? bag.removeLast() : rd.nextInt(-4,5));
            }
        }
        static int depth(int i) { return 32-Integer.numberOfLeadingZeros(i); }
        static int mirror(int i) { int base = Integer.highestOneBit(i); return 3*base-1-i; }
        int height() { return depth(keys.lastKey()); }
        int lca(int i, int j) {
            while(i!=j) { if(i>j)i/=2; else j/=2; }
            return i;
        }
        String encode(boolean inverted) {
            List<Integer> out = new ArrayList<>();
            List<Integer> todo = new ArrayList<>(List.of(1));
            for(int i=0; i<todo.size(); ++i) {
                int index=todo.get(i);
                out.add(keys.get(index));
                if (keys.containsKey(index)) {
                    todo.add(2*index+(inverted?1:0)); todo.add(2*index+(inverted?0:1));
                }
            }
            while (!out.isEmpty() && out.getLast()==null) out.removeLast();
            return out.toString();
        }
        List<Integer> order(int index,int phase) {
            var out = new ArrayList<Integer>();
            if (!keys.containsKey(index)) return out;
            if (phase==0) out.add(index);
            out.addAll(order(index*2,phase));
            if (phase==1) out.add(index);
            out.addAll(order(index*2+1,phase));
            if (phase==2) out.add(index);
            return out;
        }
        List<Integer> values(int phase) { return order(1,phase).stream().map(keys::get).toList(); }
        List<List<Integer>> levels() {
            var levels = new ArrayList<List<Integer>>();
            keys.forEach((idx,key)->{
                if (depth(idx)>levels.size()) levels.add(new ArrayList<>());
                levels.getLast().add(key);
            });
            return levels;
        }
        int diameter() {
            int best=0;
            for (int i:keys.keySet()) for (int j:keys.keySet())
                best=Math.max(best,depth(i)+depth(j)-2*depth(lca(i,j)));
            return best;
        }
        long maxPath() {
            long best=Long.MIN_VALUE;
            for(int i:keys.keySet()) for(int j:keys.keySet()) {
                int ancestor=lca(i,j);
                long total=keys.get(ancestor);
                for(int a=i;a!=ancestor;a/=2) total+=keys.get(a);
                for(int b=j;b!=ancestor;b/=2) total+=keys.get(b);
                best=Math.max(best,total);
            }
            return best;
        }
        int pathCount(int target) {
            int result=0;
            for(int i:keys.keySet()) {
                long sum=0;
                for(int j=i; j>0; j/=2) if ((sum+=keys.get(j)) == target) result++;
            }
            return result;
        }
        boolean rootPath(int target) {
            for (int i:keys.keySet()) if(!keys.containsKey(2*i)&&!keys.containsKey(2*i+1)) {
                long sum=0;
                for(int j=i;j>0;j/=2)sum+=keys.get(j);
                if(sum==target)return true;
            }
            return false;
        }
        boolean symmetric() {
            return keys.entrySet().stream().allMatch(e->e.getValue().equals(keys.get(mirror(e.getKey()))));
        }
        boolean searchTree() {
            var v=values(1);
            return IntStream.range(1,v.size()).allMatch(i->v.get(i)>v.get(i-1));
        }
    }

    private static Trace check(String id,String input,Object expected) throws Exception {
        var l=Catalog.get(id);
        Trace t=l.algorithm().run(input);
        assertEquals(String.valueOf(expected),t.result(),()->id+"  "+input);
        assertTrue(t.last().stack().isEmpty());
        for(int i=0;i<t.size();++i) {
            var f=t.at(i);
            for(Network net:f.board().networks()) {
                var ids=new HashSet<Integer>();
                for(Vertex v:net.nodes())assertTrue(ids.add(v.id()));
                for(Edge e:net.edges())assertTrue(ids.contains(e.from())&&ids.contains(e.to()));
            }
        }
        return t;
    }

    @Test void traversalsRestorationAndShapeAgainstCompleteArray() throws Exception {
        Random rd=new Random(1042026);
        for (int test=0;test<46;test++) {
            var tree=new Sample(rd,false);
            String in=tree.encode(false);
            check("preorder",in,tree.values(0)); check("inorder",in,tree.values(1));
            check("postorder",in,tree.values(2)); check("level",in,tree.levels());
            check("right-view",in,tree.levels().stream().map(List::getLast).toList());
            check("invert",in,tree.encode(true));
            Trace d=check("depth",in,tree.height());
            assertEquals(tree.height()+1,d.last().stats().maxDepth());
            check("symmetric",in,tree.symmetric());
            check("valid-bst",in,tree.searchTree());
            Trace flat=check("flatten",in,tree.values(0));
            var net=flat.last().board().networks().getFirst();
            assertEquals(tree.keys.size()-1,net.edges().size());
            assertTrue(net.edges().stream().allMatch(e->e.label().equals("R")));
            var labels=net.nodes().stream().collect(Collectors.toMap(Vertex::id,Vertex::label));
            var next=net.edges().stream().collect(Collectors.toMap(Edge::from,Edge::to));
            List<Integer> chain=new ArrayList<>();
            for(Integer p=0;p!=null;p=next.get(p)) {
                assertTrue(chain.size()<tree.keys.size(),"右链成环");
                chain.add(Integer.parseInt(labels.get(p)));
            }
            assertEquals(tree.values(0),chain);
        }
    }

    @Test void allEndpointPairsAndUpwardPathsProvideIndependentAnswers() throws Exception {
        Random rd=new Random(124437);
        for (int test=0;test<72;test++) {
            var tree=new Sample(rd,false);
            String in=tree.encode(false);
            int target=rd.nextInt(-8,9);
            check("diameter",in,tree.diameter());
            check("max-path",in,tree.maxPath());
            check("path-sum",in+"\n"+target,tree.rootPath(target));
            Trace count=check("path-count",in+"\n"+target,tree.pathCount(target));
            assertEquals(List.of("0=1"),count.last().board().lanes().getFirst().values());
        }
    }

    @Test void reconstructionAndAncestorIdentity() throws Exception {
        Random rd=new Random(105236);
        for (int test=0;test<68;test++) {
            var sample=new Sample(rd,true);
            check("build-tree",sample.values(0)+"\n"+sample.values(1),sample.encode(false));
            var ids=sample.order(1,0);
            if(ids.size()>=2) {
                Collections.shuffle(ids,rd);
                int a=ids.get(0), b=ids.get(1);
                check("lca",sample.encode(false)+"\n"+sample.keys.get(a)+"\n"+sample.keys.get(b),
                        sample.keys.get(sample.lca(a,b)));
            }
        }
    }

    @Test void nthInOrderStatisticAndBalancedConstruction() throws Exception {
        Random rd=new Random(230108);
        for(int test=0;test<52;test++) {
            Sample sample=new Sample(rd,true);
            var keys=sample.keys.values().stream().sorted().toList();
            int i=0;
            for(int id:sample.order(1,1)) sample.keys.put(id,keys.get(i++));
            int k=rd.nextInt(1,keys.size()+1);
            check("valid-bst",sample.encode(false),true);
            check("kth-bst",sample.encode(false)+"\n"+k,keys.get(k-1));
            var tr=Catalog.get("sorted-bst").algorithm().run(keys.toString());
            check("inorder",tr.result(),keys);
            check("valid-bst",tr.result(),true);
            assertEquals(String.valueOf(32-Integer.numberOfLeadingZeros(keys.size())),
                    Catalog.get("depth").algorithm().run(tr.result()).result());
        }
    }

    @Test void rejectContradictoryTraversalDataAndIllegalQueries() {
        for(var e: Map.of("build-tree","1 2 3\n3 1 2","lca","1 2\n2\n3","sorted-bst","1 1",
                "kth-bst","4 8\n1","max-path","[]","symmetric","1 null null 9").entrySet())
            assertThrows(IllegalArgumentException.class,()->Catalog.get(e.getKey()).algorithm().run(e.getValue()));
    }
}
