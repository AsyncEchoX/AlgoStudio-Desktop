package cn.algostudio.library;

import cn.algostudio.core.*;
import org.junit.jupiter.api.Test;
import java.util.*;
import java.util.stream.IntStream;
import static org.junit.jupiter.api.Assertions.*;

class StackReferenceTest {
    private static Trace run(String id, String input) throws Exception {
        return Catalog.get(id).algorithm().run(input);
    }

    @Test void exhaustiveShortBracketsAgainstPairCancellation() throws Exception {
        String symbols = "()[]{}";
        for (int len = 0; len <= 4; len++) {
            int total = (int)Math.pow(6, len);
            for (int pattern=0; pattern<total; pattern++) {
                int x = pattern;
                StringBuilder text = new StringBuilder();
                for (int i=0; i<len; i++) { text.append(symbols.charAt(x%6)); x/=6; }
                String input = text.toString(), copy = input;
                while (true) {
                    String simplified = copy.replace("()", "").replace("[]", "").replace("{}", "");
                    if (simplified.equals(copy)) break;
                    copy = simplified;
                }
                assertEquals(Boolean.toString(copy.isEmpty()), run("valid-brackets", input).result(), input);
            }
        }
    }

    @Test void minStackAgainstLinearSearchAfterMixedOperations() throws Exception {
        var random = new Random(155L);
        for (int trial=0; trial<80; trial++) {
            List<Integer> data = new ArrayList<>(), expected = new ArrayList<>();
            StringJoiner ops = new StringJoiner(" ");
            for (int n=0; n<35; n++) {
                int action = data.isEmpty() ? 0 : random.nextInt(5);
                switch (action) {
                    case 0,1 -> {
                        int x = random.nextInt(-5, 6);
                        ops.add(Integer.toString(x));
                        data.add(x);
                    }
                    case 2 -> { ops.add("pop"); data.removeLast(); }
                    case 3 -> { ops.add("top"); expected.add(data.getLast()); }
                    case 4 -> { ops.add("min"); expected.add(Collections.min(data)); }
                    default -> throw new AssertionError();
                }
            }
            var result = run("min-stack", ops.toString());
            assertEquals(expected.toString(), result.result(), ops.toString());
            var lanes = result.last().board().lanes();
            assertEquals(data.toString(), lanes.get(1).values().toString());
            for (int i=0; i<data.size(); i++)
                assertEquals(Collections.min(data.subList(0, i+1)).toString(), lanes.get(2).values().get(i));
        }
    }

    @Test void nextGreaterAgainstDirectSuffixSearch() throws Exception {
        var random = new Random(496);
        for (int trial=0; trial<85; trial++) {
            var a = new ArrayList<>(IntStream.range(-10, random.nextInt(-10, 10)).boxed().toList());
            Collections.shuffle(a, random);
            var queries = new ArrayList<>(a.subList(0,random.nextInt(a.size()+1)));
            Collections.shuffle(queries, random);
            List<Integer> expected = new ArrayList<>();
            for (int value : queries) {
                int greater = -1;
                for (int j=a.indexOf(value)+1; j<a.size(); j++)
                    if (a.get(j)>value) { greater=a.get(j); break; }
                expected.add(greater);
            }
            String input = queries + "\n" + a;
            assertEquals(expected.toString(), run("next-greater", input).result(), input);
        }
    }

    @Test void histogramAgainstAllRectangles() throws Exception {
        var random = new Random(84);
        for (int trial=0; trial<140; trial++) {
            int[] h = random.ints(random.nextInt(20),0,13).toArray();
            int best=0;
            for (int i=0; i<h.length; i++)
                for (int j=i+1; j<=h.length; j++)
                    best = Math.max(best,(j-i)*Arrays.stream(h, i, j).min().orElseThrow());
            var trace = run("histogram",Arrays.toString(h));
            assertEquals(Integer.toString(best),trace.result(),Arrays.toString(h));
            int pops = 0;
            for (int i=0;i<trace.size();i++) {
                Frame f = trace.at(i);
                if (f.op()==Op.POP) pops++;
                if (f.op()==Op.PUSH) {
                    var st = f.board().lanes().get(1).values().stream().mapToInt(Integer::parseInt).toArray();
                    for (int j=1; j<st.length; j++) assertTrue(h[st[j-1]] < h[st[j]]);
                }
            }
            assertEquals(h.length, pops);
            if (best>0) {
                var lane=trace.last().board().lanes().getFirst();
                assertEquals(best,(lane.hi()-lane.lo())*Arrays.stream(h,lane.lo(),lane.hi()).min().orElseThrow());
            }
        }
    }

    private record Text(String encoded, String decoded) {}
    private Text group(Random random, int depth) {
        StringBuilder encoded = new StringBuilder(), decoded = new StringBuilder();
        int length = random.nextInt(1,4);
        for (int i=0; i<length; i++) {
            if (depth>0 && random.nextBoolean()) {
                int count = random.nextInt(1,4);
                Text child = group(random, depth-1);
                encoded.append(count).append('[').append(child.encoded).append(']');
                decoded.append(child.decoded.repeat(count));
            } else {
                char c = "ab山".charAt(random.nextInt(3));
                encoded.append(c); decoded.append(c);
            }
        }
        return new Text(encoded.toString(),decoded.toString());
    }

    @Test void decodingAgainstGeneratedExpressionTrees() throws Exception {
        var random = new Random(394L);
        for (int i=0;i<100;i++) {
            Text sample=group(random,3);
            if (sample.encoded.length()<=128 && sample.decoded.length()<=1024)
                assertEquals(sample.decoded,run("decode-string",sample.encoded).result(),sample.encoded);
        }
    }

    @Test void heapOrdersSelectionFrequenciesAndMediansAgainstSorting() throws Exception {
        var random = new Random(295_215_347);
        for (int trial=0; trial<90; trial++) {
            int[] a = random.ints(random.nextInt(1,19),-7,8).toArray();
            if (trial%9==0) a[0]=Integer.MIN_VALUE;
            if (trial%11==0) a[a.length-1]=Integer.MAX_VALUE;
            String input=Arrays.toString(a);
            int[] sorted=a.clone();
            Arrays.sort(sorted);
            Trace min=run("heap-ops",input+"\nmin");
            Trace max=run("heap-ops",input+"\nmax");
            assertEquals(Arrays.toString(sorted),min.result());
            var desc=new ArrayList<>(Arrays.stream(sorted).boxed().toList());
            Collections.reverse(desc);
            assertEquals(desc.toString(),max.result());
            for(var sequence:List.of(min,max)) {
                for(int i=1;i<sequence.size();i++) {
                    var frame=sequence.at(i);
                    if(frame.op()!=Op.SWAP) continue;
                    var old=sequence.at(i-1).board().lanes().get(1).values();
                    var heap=frame.board().lanes().get(1);
                    List<String> copy=new ArrayList<>(old);
                    Collections.swap(copy,heap.a(),heap.b());
                    assertEquals(copy,heap.values());
                }
            }
            int k=random.nextInt(1,a.length+1);
            for(String method:List.of("kth-largest","kth-largest-heap"))
                assertEquals(Integer.toString(sorted[a.length-k]),run(method,input+"\n"+k).result(),method+" "+input);

            var medians=new ArrayList<Double>();
            for(int i=1;i<=a.length;i++) {
                int[] prefix=Arrays.copyOf(a,i);
                Arrays.sort(prefix);
                medians.add(((long)prefix[(i-1)/2]+prefix[i/2])/2.0);
            }
            assertEquals(medians.toString(),run("stream-median",input).result(),input);

            var raw=Arrays.stream(a).boxed().toList();
            var keys = new ArrayList<>(new LinkedHashSet<>(raw));
            keys.sort(Comparator.<Integer>comparingInt(x -> Collections.frequency(raw,x)).reversed());
            int limit=random.nextInt(keys.size()+1);
            assertEquals(keys.subList(0,limit).toString(),run("top-frequency",input+"\n"+limit).result(),input);
        }
    }

    @Test void verifyTeachingSourceLocationsAndLiveQuizData() throws Exception {
        for(String id:List.of("window-max","window-slow","fixed-window","min-subarray","anagrams","min-cover",
                "cookies","stock-once","merge-intervals","non-overlap","gas-station","valid-brackets","min-stack",
                "next-greater","histogram","decode-string","stream-median","heap-ops","top-frequency",
                "kth-largest","kth-largest-heap")) {
            var lesson=Catalog.get(id);
            String[] lines=lesson.solution().split("\n");
            for(var example:lesson.examples()) {
                Trace trace=run(id,example.input());
                boolean quiz=false;
                for(int i=0;i<trace.size();i++) {
                    Frame f=trace.at(i);
                    String location=id+" "+f.number()+" @ "+f.line()+" "+lines[f.line()-1];
                    assertTrue(lesson.notes().containsKey(f.line()),location);
                    assertFalse(lines[f.line()-1].strip().equals("}"),location);
                    assertFalse(f.vars().values().stream().anyMatch(v->v.contains("[I@")),location);
                    if(f.quiz()!=null) {
                        assertTrue(i>0,location);
                        assertFalse(f.quiz().reason().isBlank(),location);
                        quiz=true;
                    }
                }
                if(example.equals(lesson.examples().getFirst())) assertTrue(quiz,id);
            }
        }
    }

    @Test void rejectInvalidOrUnboundedCases() {
        for (String s : List.of("301[x]","2a","2[ab","12","[x]","2[x]]","300[300[x]]","0[x]"))
            assertThrows(IllegalArgumentException.class, () -> run("decode-string",s),s);
        for (String s : List.of("pop","top","min","7 pop pop","abc"))
            assertThrows(IllegalArgumentException.class, () -> run("min-stack",s),s);
        assertThrows(IllegalArgumentException.class, () -> run("histogram","1 -1"));
        assertThrows(IllegalArgumentException.class, () -> run("next-greater","2\n1"));
        assertThrows(IllegalArgumentException.class, () -> run("valid-brackets","a"));
        assertThrows(IllegalArgumentException.class, () -> run("top-frequency","1 1\n2"));
        assertThrows(IllegalArgumentException.class, () -> run("heap-ops","1 2\nfoo"));
        for (String id : List.of("kth-largest","kth-largest-heap"))
            assertThrows(IllegalArgumentException.class, () -> run(id,"[]\n1"));
    }
}
