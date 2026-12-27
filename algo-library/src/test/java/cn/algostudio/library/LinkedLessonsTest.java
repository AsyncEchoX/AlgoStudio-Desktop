package cn.algostudio.library;

import cn.algostudio.core.*;
import cn.algostudio.core.Board.*;
import java.util.*;
import java.util.stream.IntStream;
import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.*;

final class LinkedLessonsTest {
    private static Trace verify(String id, String input, Object expected) throws Exception {
        Trace tr = Catalog.get(id).algorithm().run(input);
        assertEquals(String.valueOf(expected), tr.result(), () -> id+" "+input);
        assertTrue(tr.last().stack().isEmpty());
        for(int i = 0; i < tr.size(); ++i) {
            for (Network net : tr.at(i).board().networks()) {
                var nodes = new HashSet<Integer>();
                for (var v : net.nodes()) assertTrue(nodes.add(v.id()));
                for (var e : net.edges()) assertTrue(nodes.contains(e.from()) && nodes.contains(e.to()));
                assertTrue(nodes.containsAll(net.pointers().values()));
            }
        }
        return tr;
    }

    /** Follow the final next edges, independent of the result adapter. */
    private static void chain(Trace t, List<Integer> values) {
        var net = t.last().board().networks().getFirst();
        Map<Integer,String> labels = new HashMap<>();
        Map<Integer,Integer> next = new HashMap<>();
        for (Vertex v : net.nodes()) labels.put(v.id(), v.label());
        for (Edge e : net.edges()) if (e.label().equals("next")) assertNull(next.put(e.from(), e.to()));
        Set<Integer> seen = new HashSet<>();
        List<Integer> drawn = new ArrayList<>();
        for (Integer i = net.pointers().get("head"); i != null; i = next.get(i)) {
            assertTrue(seen.add(i), "成环");
            drawn.add(Integer.parseInt(labels.get(i)));
        }
        assertEquals(values, drawn);
    }

    private static List<Integer> randomList(Random r, int max) {
        return new ArrayList<>(r.ints(r.nextInt(max+1), -4, 5).boxed().toList());
    }

    @Test void permutationDeletionAndSortMatchIndependentListOperations() throws Exception {
        Random r = new Random(20261226);
        for (int i=0; i<65; ++i) {
            List<Integer> a = randomList(r, 14);
            String input = a.toString();
            var sorted = a.stream().sorted().toList();
            chain(verify("sort-list",input,sorted),sorted);
            var rev = a.reversed();
            verify("reverse",input,rev);
            verify("palindrome-list",input,a.equals(rev));
            var swapped = new ArrayList<>(a);
            for (int j=1; j<a.size(); j+=2) Collections.swap(swapped,j-1,j);
            chain(verify("swap-pairs",input,swapped),swapped);
            if (!a.isEmpty()) {
                int k=r.nextInt(1,a.size()+1);
                List<Integer> del=new ArrayList<>(a);
                del.remove(del.size()-k);
                chain(verify("remove-nth",input+"\n"+k,del),del);
                for (int j=0; j+k<=a.size(); j+=k) Collections.reverse(a.subList(j,j+k));
                chain(verify("reverse-k",input+"\n"+k,a),a);
            }
        }
    }

    @Test void palindromeCheckRestoresEveryOriginalObject() {
        var solver = new L_palindrome_list.Solution();
        var head = solver.list(new int[]{1,3,4,2,1});
        var nodes = new ArrayList<L_palindrome_list.Solution.ListNode>();
        for (var p = head; p != null; p=p.next) nodes.add(p);
        assertFalse(solver.isPalindrome(head));
        var p = head;
        for (var v : nodes) { assertSame(v,p); p=p.next; }
        assertNull(p);
    }

    @Test void sharedObjectsAndCyclesUseIdentityNotValues() throws Exception {
        Random r = new Random(142);
        for (int n=0;n<=13;++n) for(int entry=-1;entry<n;++entry) {
            String input=Collections.nCopies(n,4)+"\n"+entry;
            verify("cycle",input,entry!=-1);
            verify("cycle-entry",input,entry);
        }
        for (int i=0;i<60;i++) {
            List<Integer> a=randomList(r,6), b=randomList(r,6), c=randomList(r,4);
            verify("intersection", a+"\n"+b+"\n"+c, c.isEmpty()?-1:a.size());
        }
    }

    @Test void bothMergesMatchFlatSortAndRetainAllNodes() throws Exception {
        Random r = new Random(231);
        for(int i=0; i<55; ++i) {
            int k = r.nextInt(2,7);
            List<Integer> merged = new ArrayList<>();
            StringBuilder in = new StringBuilder();
            for(int j=0; j<k; ++j) {
                var a = randomList(r,6);
                Collections.sort(a); merged.addAll(a); in.append("\n").append(a);
                if (j==1) {
                    Collections.sort(merged);
                    chain(verify("merge-lists",in.substring(1),merged),merged);
                }
            }
            Collections.sort(merged);
            chain(verify("merge-k-lists",k+in.toString(),merged),merged);
        }
    }

    private static List<Integer> digits(long value) {
        return new StringBuilder(Long.toString(value)).reverse().chars().map(c -> c - '0').boxed().toList();
    }

    @Test void digitChainsMatchLongAddition() throws Exception {
        Random r = new Random(2);
        for(int i = 0; i < 80; ++i) {
            long a = r.nextLong(1_000_000_000_000L), b = r.nextLong(1_000_000_000L);
            chain(verify("add-lists",digits(a)+"\n"+digits(b),digits(a+b)),digits(a+b));
        }
    }

    @Test void copiedGraphIsIsomorphicAndDisjoint() throws Exception {
        Random r = new Random(138);
        for(int i=0;i<48;i++) {
            int n = r.nextInt(12);
            int[] vals = r.ints(n,0,4).toArray(), links = r.ints(n,-1,n).toArray();
            List<List<Integer>> expected = IntStream.range(0,n).mapToObj(j->List.of(vals[j],links[j])).toList();
            verify("random-copy",Arrays.toString(vals)+"\n"+Arrays.toString(links),expected);
            var solution = new L_random_copy.Solution();
            var first = solution.create(vals,links);
            var copy = solution.copyRandomList(first);
            var old = new HashSet<L_random_copy.Solution.Node>();
            for(var p = first; p!=null; p=p.next) old.add(p);
            for(var p = copy; p!=null; p=p.next) {
                assertFalse(old.contains(p)); assertFalse(old.contains(p.random));
            }
            assertEquals(expected,solution.encode(first)); assertEquals(expected,solution.encode(copy));
        }
    }

    @Test void lruMatchesJdkAccessOrder() throws Exception {
        Random r = new Random(146);
        for(int i=0;i<55;i++) {
            int capacity = r.nextInt(1,6);
            var m = new LinkedHashMap<Integer,Integer>(8,.75f,true);
            var ops = new StringJoiner(";");
            var out = new ArrayList<Integer>();
            for (int j=0; j<26; ++j) {
                int key = r.nextInt(-3,4);
                if(r.nextBoolean()) {
                    int val = r.nextInt(-999,1000);
                    ops.add("1 "+key+" "+val); m.put(key,val);
                    if(m.size()>capacity)m.pollFirstEntry();
                } else {
                    ops.add("0 "+key+" 0"); out.add(m.getOrDefault(key,-1));
                }
            }
            Trace tr=verify("lru",capacity+"\n"+ops,out);
            List<String> displayed = tr.last().board().networks().getFirst().nodes().stream().map(Vertex::label).toList();
            assertEquals(m.reversed().keySet().stream().map(String::valueOf).toList(),displayed.subList(1,displayed.size()-1));
        }
    }

    @Test void malformedInputsAreRejectedBeforeExecution() {
        for (var e : Map.of("remove-nth","1 2\n3","cycle","3 3\n2","reverse-k","2 3\n0",
                "merge-lists","4 2\n1","random-copy","7\n1","lru","0\n[]","add-lists","1 0\n3",
                "merge-k-lists","2\n4 2\n5").entrySet()) {
            assertThrows(IllegalArgumentException.class, () -> Catalog.get(e.getKey()).algorithm().run(e.getValue()));
        }
    }
}
