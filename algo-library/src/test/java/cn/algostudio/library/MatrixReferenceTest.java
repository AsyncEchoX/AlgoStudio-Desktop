package cn.algostudio.library;

import cn.algostudio.core.*;
import org.junit.jupiter.api.Test;
import java.util.*;
import java.util.stream.*;
import static org.junit.jupiter.api.Assertions.*;

class MatrixReferenceTest {
    private static Trace run(String id,String input) throws Exception {
        return Catalog.get(id).algorithm().run(input);
    }
    private static List<String> cells(int[][] a) {
        return Arrays.stream(a).flatMapToInt(Arrays::stream).mapToObj(Integer::toString).toList();
    }
    @Test void zeroesOnlyFollowOriginalZeroes() throws Exception {
        Random random = new Random(73L);
        for(int trial=0;trial<95;trial++) {
            int m=random.nextInt(1,9), n=random.nextInt(1,9);
            int[][] input=new int[m][n], expected=new int[m][n];
            for(int i=0;i<m;i++) for(int j=0;j<n;j++)
                input[i][j]=random.nextInt(-4,5);
            for(int i=0;i<m;i++) for(int j=0;j<n;j++) {
                boolean zero=false;
                for (int k=0;k<m;k++) if (input[k][j]==0) zero=true;
                for (int k=0;k<n;k++) if (input[i][k]==0) zero=true;
                expected[i][j]=zero?0:input[i][j];
            }
            Trace trace=run("matrix-zeroes",Arrays.deepToString(input));
            assertEquals(Arrays.deepToString(expected),trace.result());
            assertEquals(cells(input),trace.at(0).board().grids().getFirst().values());
            assertEquals(cells(expected),trace.last().board().grids().getFirst().values());
        }
    }

    @Test void inPlaceRotationAgainstCoordinateMappingAndSwapCount() throws Exception {
        Random random=new Random(48L);
        for(int n=0;n<=16;n++) {
            int[][] a=new int[n][n],expected=new int[n][n];
            for(int i=0;i<n;i++) for(int j=0;j<n;j++) {
                a[i][j]=random.nextInt();
                expected[j][n-1-i]=a[i][j];
            }
            Trace trace=run("rotate-image",Arrays.deepToString(a));
            assertEquals(Arrays.deepToString(expected),trace.result());
            assertEquals(cells(expected),trace.last().board().grids().getFirst().values());
            assertEquals(n*(n-1)/2+n*(n/2),trace.last().stats().swaps());
            for(int i=1;i<trace.size();i++) if(trace.at(i).op()==Op.SWAP) {
                var original=trace.at(i-1).board().grids().getFirst();
                var after=trace.at(i).board().grids().getFirst();
                var copy=new ArrayList<>(original.values());
                Collections.swap(copy,original.current(),original.deps().getFirst());
                assertEquals(copy,after.values());
            }
        }
    }

    @Test void spiralAgainstTurnOnVisitedOrWallWalker() throws Exception {
        int[] dr={0,1,0,-1},dc={1,0,-1,0};
        for(int m=1;m<=9;m++) for(int n=1;n<=9;n++) {
            int[][] a=new int[m][n];
            for(int i=0;i<m;i++) for(int j=0;j<n;j++) a[i][j]=i*n+j;
            boolean[][] seen=new boolean[m][n];
            int r=0,c=0,facing=0;
            List<Integer> order=new ArrayList<>();
            for(int i=0;i<m*n;i++) {
                assertFalse(seen[r][c]);
                order.add(a[r][c]);
                seen[r][c]=true;
                int nr=r+dr[facing], nc=c+dc[facing];
                if(nr<0||nr==m||nc<0||nc==n||seen[nr][nc]) facing=(facing+1)%4;
                r+=dr[facing]; c+=dc[facing];
            }
            Trace trace=run("spiral-matrix",Arrays.deepToString(a));
            assertEquals(order.toString(),trace.result());
            assertEquals(order,trace.last().board().grids().getFirst().path());
            assertEquals(order.toString(),trace.last().board().lanes().getFirst().values().toString());
        }
    }

    private void checkSearch(int[][] a, int target, String id) throws Exception {
        boolean present=Arrays.stream(a).flatMapToInt(Arrays::stream).anyMatch(x->x==target);
        String input=Arrays.deepToString(a)+"\n"+target;
        var trace=run(id,input);
        assertEquals(Boolean.toString(present),trace.result(),input);
        int m=a.length,n=m==0?0:a[0].length;
        if(id.equals("search-matrix")) {
            int lo=0,hi=m*n;
            for(int i=0;i<trace.size();i++) {
                var f=trace.at(i);
                var row=f.board().lanes().getFirst();
                assertTrue(row.lo()>=lo&&row.hi()<=hi&&row.lo()<=row.hi());
                if(f.op()==Op.MOVE_POINTER) assertTrue(row.hi()-row.lo()<hi-lo);
                lo=row.lo(); hi=row.hi();
                assertEquals(lo,row.pointers().get("left"));
                assertEquals(hi,row.pointers().get("right"));
                for(int j=0;j<lo;j++) assertTrue(a[j/n][j%n]<target);
                for(int j=hi;j<m*n;j++) assertTrue(a[j/n][j%n]>=target);
                if(f.op()==Op.COMPARE) {
                    int mid=row.pointers().get("mid");
                    assertTrue(lo<=mid&&mid<hi);
                    assertEquals(mid,f.board().grids().getFirst().current());
                }
            }
            assertEquals(lo,hi);
        } else {
            var path=trace.last().board().grids().getFirst().path();
            assertTrue(path.size()<=Math.max(0,m+n-1));
            for(int i=1;i<path.size();i++) {
                int p=path.get(i-1),q=path.get(i);
                if(a[p/n][p%n]<target) assertEquals(p+n,q);
                else assertEquals(p-1,q);
            }
        }
    }

    @Test void bothSearchOrdersAgainstLinearSearch() throws Exception {
        var random=new Random(74240L);
        for(int trial=0;trial<100;trial++) {
            int m=random.nextInt(1,10), n=random.nextInt(1,10);
            int[][] rowOrder=new int[m][n], monotonic=new int[m][n];
            int value=-65;
            for(int i=0;i<m;i++) for(int j=0;j<n;j++) {
                value+=j==0?random.nextInt(1,4):random.nextInt(4);
                rowOrder[i][j]=value;
                int previous=Math.max(i==0?-15:monotonic[i-1][j],j==0?-15:monotonic[i][j-1]);
                monotonic[i][j]=previous+random.nextInt(4);
            }
            int r=random.nextInt(m), c=random.nextInt(n);
            checkSearch(rowOrder,trial%2==0?rowOrder[r][c]:random.nextInt(-90,90),"search-matrix");
            checkSearch(monotonic,trial%2==0?monotonic[r][c]:random.nextInt(-30,30),"search-matrix-ii");
        }
        for(String id:List.of("search-matrix","search-matrix-ii")) {
            checkSearch(new int[0][0],0,id);
            checkSearch(new int[][]{{2,3},{4,5}},Integer.MAX_VALUE,id);
            checkSearch(new int[][]{{2,3},{4,5}},Integer.MIN_VALUE,id);
        }
    }

    @Test void predictionsAndAllFrameLocations() throws Exception {
        for(String id:List.of("matrix-zeroes","spiral-matrix","rotate-image","search-matrix","search-matrix-ii",
                "single-number","majority-element","sort-colors","next-permutation","find-duplicate")) {
            var lesson=Catalog.get(id);
            var lines=lesson.solution().split("\n");
            for(Example e:lesson.examples()) {
                Trace trace=run(id,e.input());
                boolean quiz=false;
                for(int i=0;i<trace.size();i++) {
                    var frame=trace.at(i);
                    assertTrue(lesson.notes().containsKey(frame.line()),id+" @ "+frame.line());
                    assertTrue(frame.line()>4 && !lines[frame.line()-1].strip().equals("}"),id+" @ "+frame.line());
                    if(frame.quiz()!=null) {
                        assertTrue(i>0);
                        assertFalse(frame.quiz().reason().isBlank());
                        quiz=true;
                    }
                    for(var grid:frame.board().grids()) {
                        assertTrue(grid.current()>=-1 && grid.current()<grid.values().size(),id);
                        for(int cell:grid.deps()) assertTrue(cell>=0&&cell<grid.values().size(),id);
                    }
                }
                if(e.equals(lesson.examples().getFirst())) assertTrue(quiz,id);
            }
        }
    }

    @Test void preconditionAndSizeLimits() {
        assertThrows(IllegalArgumentException.class,()->run("matrix-zeroes","1 2;3"));
        assertThrows(IllegalArgumentException.class,()->run("spiral-matrix",Arrays.deepToString(new int[17][1])));
        assertThrows(IllegalArgumentException.class,()->run("rotate-image","1 2 3;4 5 6"));
        assertThrows(IllegalArgumentException.class,()->run("search-matrix","1 3;2 4\n3"));
        assertThrows(IllegalArgumentException.class,()->run("search-matrix-ii","1 3;2 1\n3"));
        assertThrows(IllegalArgumentException.class,()->run("search-matrix",Arrays.deepToString(new int[16][16])+"\n3"));
    }
}
