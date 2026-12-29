package cn.algostudio.library;

import cn.algostudio.core.*;
import cn.algostudio.core.Board.*;
import org.junit.jupiter.api.Test;
import java.util.*;
import java.util.regex.*;
import static org.junit.jupiter.api.Assertions.*;

final class AdvancedLessonsTest {
    private static Trace verify(String id, String input, Object expected) throws Exception {
        Trace t=Catalog.get(id).algorithm().run(input);
        assertEquals(String.valueOf(expected),t.result(),()->id+" "+input);
        assertTrue(t.last().stack().isEmpty());
        return t;
    }

    private static long sum(int[] a,int l,int r) {
        long x=0;
        for(int i=l;i<r;i++) x+=a[i];
        return x;
    }

    @Test void mutableRangeSumsMatchDirectScanAndEveryDisplayedBlock() throws Exception {
        Random rd=new Random(307);
        Pattern label=Pattern.compile("\\[(\\d+),(\\d+)\\) (-?\\d+)");
        for(int trial=0;trial<70;++trial) {
            int n=trial==0 ? 32 : rd.nextInt(1,33);
            int[] a=rd.ints(n).toArray();
            String values=Arrays.toString(a);
            StringJoiner commands=new StringJoiner(";");
            var expected=new ArrayList<Long>();
            for(int j=0;j<20;j++) {
                int i=rd.nextInt(n);
                if(rd.nextBoolean()) {
                    int v=rd.nextInt(); a[i]=v;
                    commands.add("1 "+i+" "+v);
                } else {
                    int right=rd.nextInt(i,n);
                    expected.add(sum(a,i,right+1)); commands.add("0 "+i+" "+right);
                }
            }
            String in=values+"\n"+commands;
            var bit=verify("fenwick",in,expected).last().board();
            assertEquals(Arrays.toString(a),bit.lanes().getFirst().values().toString());
            var cells=bit.lanes().getLast().values();
            assertEquals("0",cells.getFirst());
            for(int i=1;i<=n;i++)assertEquals(sum(a,i-Integer.lowestOneBit(i),i),Long.parseLong(cells.get(i)));
            var seg=verify("segment-tree",in,expected).last().board();
            assertEquals(Arrays.toString(a),seg.lanes().getFirst().values().toString());
            var graph=seg.networks().getFirst();
            assertEquals(2*n-1,graph.nodes().size());
            assertEquals(2*n-2,graph.edges().size());
            for(Vertex vertex:graph.nodes()) {
                var m=label.matcher(vertex.label());
                assertTrue(m.matches(),vertex::label);
                assertEquals(sum(a,Integer.parseInt(m.group(1)),Integer.parseInt(m.group(2))),Long.parseLong(m.group(3)));
            }
        }
    }

    @Test void trieAgainstStringSetAndDistinctPrefixes() throws Exception {
        Random rd=new Random(208);
        for(int trial=0;trial<80;++trial) {
            var words=new HashSet<String>(); var prefixes=new HashSet<String>();
            var ops=new StringJoiner(" "); var expected=new ArrayList<Boolean>();
            for(int i=0;i<15;i++) {
                StringBuilder text=new StringBuilder();
                for(int j=rd.nextInt(1,5);j>0;j--) text.append((char)('a'+rd.nextInt(3)));
                String word=text.toString();
                int op=rd.nextInt(3);
                if(op==0) {
                    words.add(word); ops.add("+"+word);
                    for(int j=1; j<=word.length(); j++) prefixes.add(word.substring(0,j));
                } else if(op==1) {
                    ops.add("?"+word); expected.add(words.contains(word));
                } else {
                    ops.add("^"+word); expected.add(words.stream().anyMatch(s->s.startsWith(word)));
                }
            }
            var graph=verify("trie",ops.toString(),expected).last().board().networks().getFirst();
            assertEquals(prefixes.size()+1,graph.nodes().size());
            assertEquals(prefixes.size(),graph.edges().size());
            assertEquals(words.size(),graph.nodes().stream().filter(v->v.label().endsWith("*")).count());
        }
    }

    @Test void repeatedFindCompressesOnlyVisitedPaths() throws Exception {
        Random rd=new Random(1971);
        for(int trial=0;trial<90;trial++) {
            int n=rd.nextInt(1,26);
            int[] p=new int[n];
            for(int i=0;i<n;i++)p[i]=rd.nextInt(i+1);
            int[] q=rd.ints(rd.nextInt(1,15),0,n).toArray();
            String in=Arrays.toString(p)+"\n"+Arrays.toString(q);
            var roots=new ArrayList<Integer>();
            for(int x:q) {
                var path=new ArrayList<Integer>();
                int node=x;
                while(node!=p[node]){path.add(node); node=p[node];}
                roots.add(node);
                for(int y:path)p[y]=node;
            }
            var b=verify("compression",in,List.of(roots,Arrays.stream(p).boxed().toList())).last().board();
            assertEquals(Arrays.toString(p),b.lanes().getFirst().values().toString());
            var net=b.networks().getFirst();
            for(Edge e:net.edges())assertEquals(p[e.to()],e.from());
        }
        Trace twice=Catalog.get("compression").algorithm().run("0 0 1 2 3 4\n5 5");
        assertEquals(8,twice.last().stats().calls());
        assertEquals(6,twice.last().stats().maxDepth());
    }

    @Test void rejectBadDomains() {
        for(var e:Map.of("trie","+Zebra","compression","1 0\n0","fenwick","[]\n[]",
                "segment-tree","1 2\n0 0 2","bst","3 12","red-black","1 2 3","avl","7 0").entrySet())
            assertThrows(IllegalArgumentException.class,()->Catalog.get(e.getKey()).algorithm().run(e.getValue()));
    }
}
