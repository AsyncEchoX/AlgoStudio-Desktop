package cn.algostudio.library;

import cn.algostudio.core.*;
import org.junit.jupiter.api.Test;
import java.util.*;
import java.util.stream.IntStream;
import static org.junit.jupiter.api.Assertions.*;

class TricksReferenceTest {
    private static Trace run(String id, String input) throws Exception {
        return Catalog.get(id).algorithm().run(input);
    }

    @Test void oddOccurrenceAgainstCountsIncludingSignBit() throws Exception {
        Random random = new Random(136);
        for(int trial=0;trial<90;trial++) {
            int count=random.nextInt(1,13);
            List<Integer> unique=new ArrayList<>(random.ints().distinct().limit(count).boxed().toList());
            if(trial==0) unique.set(0,Integer.MIN_VALUE);
            if(trial==1) unique.set(0,0);
            List<Integer> data=new ArrayList<>(unique);
            data.addAll(unique.subList(1,unique.size()));
            Collections.shuffle(data,random);
            int expected=data.stream().filter(x->Collections.frequency(data,x)==1).findFirst().orElseThrow();
            Trace trace=run("single-number",data.toString());
            assertEquals(Integer.toString(expected),trace.result());
            String bits=String.join("",trace.last().board().lanes().getLast().values());
            assertEquals(32,bits.length());
            assertEquals(expected,Integer.parseUnsignedInt(bits,2));
        }
    }

    @Test void majorityAgainstSortedMiddleAndResidualVoteCount() throws Exception {
        Random random=new Random(169);
        for(int trial=0;trial<110;trial++) {
            int n=random.nextInt(1,28), m=random.nextInt(n/2+1,n+1), candidate=random.nextInt(-6,7);
            var data=new ArrayList<>(Collections.nCopies(m,candidate));
            data.addAll(random.ints(n-m,-6,7).boxed().toList());
            Collections.shuffle(data,random);
            var sorted=new ArrayList<>(data); Collections.sort(sorted);
            Trace trace=run("majority-element",data.toString());
            assertEquals(sorted.get(n/2).toString(),trace.result());
            var votes=trace.last().board().lanes().getLast().values();
            assertFalse(votes.isEmpty());
            assertTrue(votes.stream().allMatch(trace.result()::equals));
        }
    }

    @Test void everyShortTernaryWordAndNextLexicographicPermutation() throws Exception {
        for (int n=0;n<=5;n++) {
            // Enumerate words in lexicographic order. Equal multisets form a complete permutation list.
            Map<String,List<String>> groups=new LinkedHashMap<>();
            for(int code=0;code<(int)Math.pow(3,n);code++) {
                int[] a=new int[n];
                int number=code;
                for(int i=n-1;i>=0;i--) {a[i]=number%3; number/=3;}
                var source=Arrays.toString(a);
                Arrays.sort(a);
                groups.computeIfAbsent(Arrays.toString(a),k->new ArrayList<>()).add(source);
            }
            for(var entry:groups.entrySet()) {
                List<String> order=entry.getValue();
                for(int i=0;i<order.size();i++) {
                    var trace=run("sort-colors",order.get(i));
                    assertEquals(entry.getKey(),trace.result(),order.get(i));
                    assertEquals(n,IntStream.range(0,trace.size()).filter(k->trace.at(k).op()==Op.READ).count());
                    assertEquals(trace.result(),trace.last().board().lanes().getFirst().values().toString());
                    for (int k=0;k<trace.size();k++) {
                        var frame=trace.at(k);
                        if (!frame.vars().containsKey("nums[i]")) continue;
                        int current=Integer.parseInt(frame.vars().get("i"));
                        assertEquals(frame.board().lanes().getFirst().values().get(current),frame.vars().get("nums[i]"));
                    }
                    var next=run("next-permutation",order.get(i));
                    assertEquals(order.get((i+1)%order.size()),next.result(),order.get(i));
                    assertEquals(next.result(),next.last().board().lanes().getFirst().values().toString());
                }
            }
        }
    }

    @Test void repeatedValueAgainstFrequencyTableAndCheckedSuccessors() throws Exception {
        var random=new Random(287);
        for(int trial=0;trial<150;trial++) {
            int n=random.nextInt(1,32), duplicated=random.nextInt(1,n+1);
            var data=new ArrayList<Integer>();
            data.add(duplicated); data.add(duplicated);
            for(int value=1;value<=n;value++) if(value!=duplicated) data.add(random.nextBoolean()?duplicated:value);
            Collections.shuffle(data,random);
            var expected=data.stream().filter(x->Collections.frequency(data,x)>1).distinct().toList();
            assertEquals(1,expected.size());
            var trace=run("find-duplicate",data.toString());
            assertEquals(expected.getFirst().toString(),trace.result());
            assertEquals(data.toString(),trace.last().board().lanes().getFirst().values().toString());
            for(int i=0;i<trace.size();i++) {
                var f=trace.at(i);
                for(int pointer:f.board().lanes().getFirst().pointers().values())
                    assertTrue(pointer>=0&&pointer<data.size());
                for(var graph:f.board().networks())
                    for(var edge:graph.edges()) assertEquals(data.get(edge.from()),edge.to());
            }
        }
    }

    @Test void validateProblemPromises() {
        assertThrows(IllegalArgumentException.class,()->run("single-number","1 2"));
        assertThrows(IllegalArgumentException.class,()->run("single-number","7 7 7"));
        assertThrows(IllegalArgumentException.class,()->run("majority-element","1 2 2 1"));
        assertThrows(IllegalArgumentException.class,()->run("sort-colors","0 1 2 3"));
        assertThrows(IllegalArgumentException.class,()->run("find-duplicate","1 1 2 2"));
        assertThrows(IllegalArgumentException.class,()->run("find-duplicate","0 1 1"));
        assertThrows(IllegalArgumentException.class,()->run("find-duplicate","[]"));
    }
}
