package cn.algostudio.library;

import cn.algostudio.core.Trace;
import org.junit.jupiter.api.Test;

import java.util.*;
import static org.junit.jupiter.api.Assertions.*;

class GreedyReferenceTest {
    private static Trace run(String id, String input) throws Exception {
        return Catalog.get(id).algorithm().run(input);
    }

    private static int assign(int[] children, int[] cookies, int i, int mask) {
        if (i == children.length) return 0;
        int skip = assign(children, cookies, i + 1, mask);
        for (int j=0; j<cookies.length; j++) {
            if (((mask >>> j) & 1) == 0 && cookies[j] >= children[i])
                skip = Math.max(skip, 1 + assign(children, cookies, i+1, mask | (1 << j)));
        }
        return skip;
    }
    @Test void cookieMatchingAgainstAllAssignments() throws Exception {
        var random = new Random(455);
        for (int i=0; i<110; i++) {
            var g = random.ints(random.nextInt(7),1,7).toArray();
            var s = random.ints(random.nextInt(7),1,7).toArray();
            String input = Arrays.toString(g) + "\n" + Arrays.toString(s);
            assertEquals(Integer.toString(assign(g,s,0,0)), run("cookies", input).result(), input);
        }
    }

    @Test void stockAgainstAllOrderedDayPairs() throws Exception {
        var random = new Random(121);
        for (int i=0; i<130; i++) {
            int[] p = random.ints(random.nextInt(22), 0, 100).toArray();
            int best = 0;
            for (int buy=0; buy<p.length; buy++)
                for (int sell=buy+1; sell<p.length; sell++) best = Math.max(best, p[sell] - p[buy]);
            assertEquals(Integer.toString(best), run("stock-once", Arrays.toString(p)).result());
        }
    }

    @Test void stationAgainstCompleteRingSimulations() throws Exception {
        var random = new Random(134);
        for (int trial=0; trial<140; trial++) {
            int n = random.nextInt(12);
            var gas = random.ints(n, 0, 6).toArray();
            var cost = random.ints(n, 0, 6).toArray();
            int first = -1;
            outer: for (int start=0; start<n; start++) {
                long balance = 0;
                for (int d=0; d<n; d++) {
                    int i = (start+d) % n;
                    balance += (long)gas[i] - cost[i];
                    if (balance < 0) continue outer;
                }
                first = start;
                break;
            }
            var input = Arrays.toString(gas) + "\n" + Arrays.toString(cost);
            assertEquals(Integer.toString(first), run("gas-station", input).result(), input);
        }
    }

    /** Exhaustive nonoverlap choice, and independent closed-union construction using a half-unit bitmap. */
    @Test void bothIntervalConventions() throws Exception {
        var random = new Random(56435);
        for (int trial=0; trial<100; trial++) {
            int n = random.nextInt(9);
            int[][] intervals = new int[n][2];
            boolean[] coverage = new boolean[61];
            for (int i=0; i<n; i++) {
                int a = random.nextInt(-15, 6);
                int b = a + random.nextInt(1, 11);
                intervals[i] = new int[]{a,b};
                Arrays.fill(coverage, 30 + 2*a, 31 + 2*b, true);
            }
            List<int[]> union = new ArrayList<>();
            for (int i=0; i<coverage.length; i++) {
                if (!coverage[i]) continue;
                int start = i;
                while (i+1 < coverage.length && coverage[i+1]) i++;
                union.add(new int[]{(start - 30)/2, (i - 30)/2});
            }
            int best = 0;
            nextSubset: for (int subset=0; subset<(1<<n); subset++) {
                for (int i=0; i<n; i++) {
                    if ((subset & (1<<i)) == 0) continue;
                    for (int j=0; j<i; j++) {
                        if ((subset & (1<<j)) == 0) continue;
                        if (intervals[i][0] < intervals[j][1] && intervals[j][0] < intervals[i][1]) continue nextSubset;
                    }
                }
                best = Math.max(best, Integer.bitCount(subset));
            }
            String input = Arrays.deepToString(intervals);
            var joined = run("merge-intervals", input);
            assertEquals(Arrays.deepToString(union.toArray()), joined.result(), input);
            assertEquals(joined.result(), joined.last().board().lanes().getLast().values().toString());
            assertEquals(Integer.toString(n - best), run("non-overlap", input).result(), input);
        }
    }

    @Test void rejectInvalidInputs() {
        assertThrows(IllegalArgumentException.class, () -> run("stock-once", "-9 10"));
        assertThrows(IllegalArgumentException.class, () -> run("cookies", "2 4\n0 1"));
        assertThrows(IllegalArgumentException.class, () -> run("gas-station", "1 2\n1"));
        assertThrows(IllegalArgumentException.class, () -> run("merge-intervals", "2 1"));
        assertThrows(IllegalArgumentException.class, () -> run("non-overlap", "2 2"));
    }
}
