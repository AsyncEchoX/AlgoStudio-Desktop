package cn.algostudio.library;

import cn.algostudio.core.*;
import java.math.BigInteger;
import java.util.*;
import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.*;

class DpNumericReferenceTest {
    private final Random random = new Random(198_300_322L);

    private Trace check(String id, String input, Object expected) throws Exception {
        Trace h = Catalog.get(id).algorithm().run(input);
        assertEquals(String.valueOf(expected), h.result(), id + " " + input);
        assertTrue(h.last().stack().isEmpty());
        return h;
    }

    private static long choose(int n, int k) {
        BigInteger c = BigInteger.ONE;
        for (int i = 1; i <= k; i++) {
            c = c.multiply(BigInteger.valueOf(n-i+1)).divide(BigInteger.valueOf(i));
        }
        return c.longValueExact();
    }

    @Test void stairsAndTriangleAgainstBinomialCoefficients() throws Exception {
        for (int n = 0; n <= 45; n++) {
            long count = 0;
            for (int doubles = 0; doubles <= n/2; doubles++) count += choose(n-doubles,doubles);
            check("climb", Integer.toString(n), count);
        }
        List<List<Long>> triangle = new ArrayList<>();
        for (int r = 0; r < 30; r++) {
            List<Long> row = new ArrayList<>();
            for (int c = 0; c <= r; c++) row.add(choose(r,c));
            triangle.add(row);
            if (r < 8 || r == 29) check("triangle", Integer.toString(r+1), triangle);
        }
    }

    private static int stairCost(int[] cost, int index) {
        if (index >= cost.length) return 0;
        return cost[index] + Math.min(stairCost(cost,index+1),stairCost(cost,index+2));
    }

    @Test void houseCycleAndChargedStairsAgainstSubsetsAndChoices() throws Exception {
        for (int trial = 0; trial < 70; trial++) {
            int[] a = random.ints(random.nextInt(11),0,15).toArray();
            check("climb-cost", Arrays.toString(a), Math.min(stairCost(a,0),stairCost(a,1)));
            int best = 0;
            for (int mask=0; mask<(1<<a.length); mask++) {
                if ((mask & (mask << 1))!=0) continue;
                if (a.length > 1 && (mask & 1)!=0 && (mask & (1<<(a.length-1)))!=0) continue;
                int sum = 0;
                for (int i = 0; i < a.length; i++) if ((mask & (1<<i))!=0) sum += a[i];
                best = Math.max(best,sum);
            }
            check("rob-cycle",Arrays.toString(a),best);
        }
    }

    @Test void allContiguousRangesForSumAndProduct() throws Exception {
        for (int trial = 0; trial < 85; trial++) {
            int[] a = random.ints(random.nextInt(1,12),-4,5).toArray();
            int maxSum = Integer.MIN_VALUE, maxProduct = Integer.MIN_VALUE;
            for (int i = 0; i < a.length; i++) {
                int sum = 0, product = 1;
                for (int j = i; j < a.length; j++) {
                    sum += a[j];
                    product *= a[j];
                    maxSum = Math.max(maxSum, sum);
                    maxProduct = Math.max(maxProduct, product);
                }
            }
            Trace h = check("max-subarray",Arrays.toString(a),maxSum);
            Board.Lane lane = h.last().board().lanes().getFirst();
            assertTrue(lane.hi() > lane.lo());
            assertEquals(maxSum, Arrays.stream(a,lane.lo(),lane.hi()).sum());
            check("max-product",Arrays.toString(a),maxProduct);
        }
        check("max-product",Integer.toString(Integer.MIN_VALUE),Integer.MIN_VALUE);
        check("max-product",Integer.toString(Integer.MAX_VALUE),Integer.MAX_VALUE);
        assertThrows(IllegalArgumentException.class, () -> check("max-product", "2147483647 2", 0));
    }

    private int cheapest = Integer.MAX_VALUE;
    private void allRoutes(int[][] g, int r, int c, int cost) {
        cost += g[r][c];
        if (r == g.length-1 && c == g[0].length-1) cheapest = Math.min(cheapest, cost);
        if (r+1 < g.length) allRoutes(g,r+1,c,cost);
        if (c+1 < g[0].length) allRoutes(g,r,c+1,cost);
    }

    @Test void gridPathCountsCostsAndRecoveredWitness() throws Exception {
        for (int trial = 0; trial < 50; trial++) {
            int m = random.nextInt(1,7), n = random.nextInt(1,7);
            int[][] g = new int[m][];
            for (int r = 0; r < m; r++) g[r] = random.ints(n,0,21).toArray();
            cheapest = Integer.MAX_VALUE;
            allRoutes(g, 0, 0, 0);
            Trace h = check("min-path", Arrays.deepToString(g), cheapest);
            List<Integer> path = h.last().board().grids().getFirst().path();
            assertEquals(m+n-1, path.size());
            assertEquals(0, path.getFirst());
            assertEquals(m*n-1, path.getLast());
            int total = 0;
            for (int i=0; i<path.size(); i++) {
                int p=path.get(i);
                total += g[p/n][p%n];
                if (i==0) continue;
                int previous = path.get(i-1);
                assertTrue(p-previous==n || (p-previous==1 && p/n==previous/n));
            }
            assertEquals(cheapest,total);
            check("unique-paths",m+"\n"+n,choose(m+n-2,m-1));
        }
        check("unique-paths","17\n17",choose(32,16));
        int[][] high = new int[10][10];
        for (int[] row : high) Arrays.fill(row, 10_000_000);
        check("min-path", Arrays.deepToString(high), 190_000_000);
    }

    private static int bestPacking(int[] w, int[] values, int cap, int i, boolean unlimited) {
        if (i==w.length) return 0;
        int best = 0;
        for (int count = 0; count <= (unlimited?cap/w[i]:Math.min(1,cap/w[i])); count++) {
            int value = count*values[i] + bestPacking(w,values,cap-count*w[i],i+1,unlimited);
            best = Math.max(best,value);
        }
        return best;
    }

    @Test void bothKnapsacksByItemMultiplicities() throws Exception {
        for (int trial=0; trial<60; trial++) {
            int n=random.nextInt(7), capacity=random.nextInt(12);
            int[] weight=random.ints(n,1,9).toArray(), value=random.ints(n,0,16).toArray();
            String input=Arrays.toString(weight)+"\n"+Arrays.toString(value)+"\n"+capacity;
            int once=bestPacking(weight,value,capacity,0,false);
            Trace h = check("knapsack-01",input,once);
            List<Integer> route=h.last().board().grids().getFirst().path();
            if (n>0) {
                assertEquals(n+1,route.size());
                int selected=0, width=capacity+1;
                for (int i=0; i<n; i++) {
                    int jump=route.get(i)%width - route.get(i+1)%width;
                    assertTrue(jump==0 || jump==weight[n-1-i]);
                    if (jump>0) selected+=value[n-1-i];
                }
                assertEquals(once,selected);
            }
            check("knapsack-full",input,bestPacking(weight,value,capacity,0,true));
        }
        check("knapsack-full","1\n10000000\n24",240_000_000);
        assertThrows(IllegalArgumentException.class,() -> check("knapsack-full","0\n3\n7",0));
        assertThrows(IllegalArgumentException.class,() -> check("knapsack-01","1 2\n4\n8",0));
    }

    @Test void partitionByAllSignedAssignments() throws Exception {
        for (int trial=0; trial<72; trial++) {
            int[] a=random.ints(random.nextInt(1,11),1,10).toArray();
            boolean balanced=false;
            for (int mask=0; mask<1<<a.length; mask++) {
                int delta=0;
                for (int i=0;i<a.length;i++) delta+=((mask>>i)&1)==0?a[i]:-a[i];
                if (delta==0) {balanced=true; break;}
            }
            check("partition-equal",Arrays.toString(a),balanced);
        }
    }

    private int count,min;
    private void enumerateCoins(int[] coins,int at,int amount,int used) {
        if (at==coins.length) {
            if (amount==0) {
                count++;
                min=Math.min(min,used);
            }
            return;
        }
        for(int k=0;k<=amount/coins[at];k++) {
            enumerateCoins(coins,at+1,amount-k*coins[at],used+k);
        }
    }

    @Test void coinCountsAndShortestSolutionsByExplicitMultiplicities() throws Exception {
        for (int trial=0;trial<75;trial++) {
            int amount=random.nextInt(18);
            int[] coins=random.ints(1,12).distinct().limit(random.nextInt(6)).toArray();
            min=Integer.MAX_VALUE;
            count=0;
            enumerateCoins(coins,0,amount,0);
            String input=Arrays.toString(coins)+"\n"+amount;
            check("coin-count",input,count);
            Trace h = check("coin-change",input,count==0?-1:min);
            if (count!=0 && min!=0) {
                List<String> plan=h.last().board().lanes().getLast().values();
                assertEquals(min,plan.size());
                assertEquals(amount,plan.stream().mapToInt(Integer::parseInt).sum());
                for (String x:plan) assertTrue(Arrays.stream(coins).anyMatch(v -> v==Integer.parseInt(x)));
            }
        }
        assertThrows(IllegalArgumentException.class,()->check("coin-count","2 2\n8",0));
        assertThrows(IllegalArgumentException.class,()->check("coin-change","0 1\n8",0));
    }

    @Test void squaresByBreadthFirstReachability() throws Exception {
        int[] distance = new int[81];
        Arrays.fill(distance,-1);
        Queue<Integer> queue = new ArrayDeque<>();
        queue.offer(0);
        distance[0]=0;
        while(!queue.isEmpty()) {
            int current=queue.remove();
            for(int i=1;current+i*i<distance.length;i++) {
                int next=current+i*i;
                if(distance[next]>=0)continue;
                distance[next]=distance[current]+1;
                queue.offer(next);
            }
        }
        for (int n=0;n<=20;n++) check("squares",Integer.toString(n),distance[n]);
        for (int n:new int[]{31,37,50,64,73,80}) check("squares",Integer.toString(n),distance[n]);
    }
}
