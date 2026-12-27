package cn.algostudio.library;

import cn.algostudio.core.*;
import org.junit.jupiter.api.Test;
import java.util.*;
import static org.junit.jupiter.api.Assertions.*;

class WindowReferenceTest {
    private static Trace run(String id, String input) throws Exception {
        return Catalog.get(id).algorithm().run(input);
    }
    @Test void fixedWindowsAgainstIndependentCopiesAndSort() throws Exception {
        Random random = new Random(643239L);
        for (int trial = 0; trial < 125; trial++) {
            int n = random.nextInt(1, 19);
            int[] a = random.ints(n, -8, 9).toArray();
            if (trial % 11 == 0) a[0] = Integer.MIN_VALUE;
            if (trial % 13 == 0) a[n-1] = Integer.MAX_VALUE;
            int k = random.nextInt(1, n+1);
            int[] maximums = new int[n-k+1];
            long maxSum = Long.MIN_VALUE;
            for (int i = 0; i + k <= n; i++) {
                int[] wholeWindow = Arrays.copyOfRange(a, i, i+k);
                Arrays.sort(wholeWindow);
                maximums[i] = wholeWindow[k-1];
                maxSum = Math.max(maxSum, Arrays.stream(wholeWindow).asLongStream().sum());
            }
            String input = Arrays.toString(a) + "\n" + k;
            assertEquals(Double.toString((double)maxSum / k), run("fixed-window", input).result(), input);
            var fast = run("window-max", input);
            var slow = run("window-slow", input);
            assertEquals(Arrays.toString(maximums), fast.result(), input);
            assertEquals(fast.result(), slow.result(), input);
            assertEquals((n-k+1)*(k-1), slow.last().stats().comparisons());
            assertTrue(fast.last().stats().comparisons() <= 2*n);
            int pushes = 0, pops = 0;
            for (int i=0; i<fast.size(); i++) {
                var f = fast.at(i);
                if (f.op() == Op.ENQUEUE) {
                    pushes++;
                    var queue = f.board().lanes().get(1).values().stream().mapToInt(Integer::parseInt).toArray();
                    assertTrue(queue.length <= k);
                    assertEquals(pushes-1, queue[queue.length-1]);
                    assertTrue(queue[0] >= pushes-k);
                    for (int j=1; j<queue.length; j++) {
                        assertTrue(queue[j-1] < queue[j]);
                        assertTrue(a[queue[j-1]] > a[queue[j]]);
                    }
                } else if (f.op() == Op.DEQUEUE) pops++;
            }
            assertEquals(n, pushes);
            assertTrue(pops < n);
            assertEquals(fast.result(), fast.last().board().lanes().getLast().values().toString());
        }
    }

    @Test void minimumLengthAgainstEveryPairOfBoundaries() throws Exception {
        Random random = new Random(209L);
        for (int trial=0; trial<110; trial++) {
            int[] a = random.ints(random.nextInt(19), 1, 10).toArray();
            int target = random.nextInt(1, 70);
            int min = Integer.MAX_VALUE;
            for (int lo=0; lo<a.length; lo++) {
                for (int hi=lo+1; hi<=a.length; hi++) {
                    if (Arrays.stream(a, lo, hi).sum() >= target) min = Math.min(min, hi-lo);
                }
            }
            var input = Arrays.toString(a) + "\n" + target;
            assertEquals(Integer.toString(min == Integer.MAX_VALUE ? 0 : min), run("min-subarray", input).result(), input);
        }
    }

    private String sample(Random random, int n) {
        StringBuilder b = new StringBuilder();
        for (int i=0; i<n; i++) b.append("a北bA".charAt(random.nextInt(4)));
        return b.toString();
    }
    private boolean containsAll(String substring, String p) {
        var unused = new StringBuilder(substring);
        for (char c : p.toCharArray()) {
            int index = unused.indexOf(Character.toString(c));
            if (index < 0) return false;
            unused.deleteCharAt(index);
        }
        return true;
    }

    @Test void frequencyWindowsAgainstMultisetRemoval() throws Exception {
        Random random = new Random(43876L);
        for (int trial=0; trial<135; trial++) {
            String s = sample(random, random.nextInt(15));
            String p = sample(random, random.nextInt(1, 7));
            var matches = new ArrayList<Integer>();
            String answer = null;
            for (int start=0; start<s.length(); start++) {
                for (int end=start+1; end<=s.length(); end++) {
                    String candidate = s.substring(start, end);
                    if (!containsAll(candidate, p)) continue;
                    if (candidate.length() == p.length()) matches.add(start);
                    if (answer == null || candidate.length() < answer.length()) answer = candidate;
                }
            }
            String input = s + "\n" + p;
            assertEquals(matches.toString(), run("anagrams", input).result(), input);
            assertEquals(Objects.toString(answer, ""), run("min-cover", input).result(), input);
        }
    }

    @Test void domainChecksAndWorstAllowedWindow() throws Exception {
        for (var id : List.of("window-max", "window-slow", "fixed-window")) {
            assertThrows(IllegalArgumentException.class, () -> run(id, "[]\n1"));
            assertThrows(IllegalArgumentException.class, () -> run(id, "1 2\n0"));
            assertThrows(IllegalArgumentException.class, () -> run(id, "1 2\n3"));
        }
        assertThrows(IllegalArgumentException.class, () -> run("anagrams", "abc\n\"\""));
        assertThrows(IllegalArgumentException.class, () -> run("min-subarray", "2 -1 2\n3"));
        String input = Arrays.toString(new int[128]) + "\n64";
        assertEquals(run("window-max", input).result(), run("window-slow", input).result());
    }
}
