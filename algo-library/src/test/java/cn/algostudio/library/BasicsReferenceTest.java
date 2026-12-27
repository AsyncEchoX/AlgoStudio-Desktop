package cn.algostudio.library;

import cn.algostudio.core.*;
import java.util.*;
import java.util.stream.*;
import org.junit.jupiter.api.*;
import static org.junit.jupiter.api.Assertions.*;

class BasicsReferenceTest {
    private final Random rng=new Random(20261226);
    private Trace run(String id, String input)throws Exception{return Catalog.get(id).algorithm().run(input);}
    private int[] data(int n){return rng.ints(n,-6,8).toArray();}
    @TestFactory Stream<DynamicTest> sorting(){
        return Stream.of("bubble","selection","insertion","quick","merge","heap-sort").map(id->
            DynamicTest.dynamicTest(id,()->{
                Random r=new Random(1201);
                for(int j=0;j<130;j++){
                    int[] a=r.ints(r.nextInt(23),-7,9).toArray();
                    if(a.length>0 && j%5==0)a[0]=Integer.MIN_VALUE;
                    if(a.length>1 && j%7==0)a[1]=Integer.MAX_VALUE;
                    String input=Arrays.toString(a);
                    Arrays.sort(a);
                    Trace tr=run(id,input);
                    assertEquals(Arrays.toString(a),tr.result(),input);
                    assertEquals(Arrays.stream(a).mapToObj(String::valueOf).toList(),tr.last().board().lanes().getFirst().values(),input);
                    for(int i=1;i<tr.size();i++){
                        var f=tr.at(i);
                        for(var l:f.board().lanes())if(l.a()>=0){
                            var old=tr.at(i-1).board().lanes().stream().filter(x->x.name().equals(l.name())).findFirst().orElseThrow();
                            assertEquals(old.values().get(l.a()),l.values().get(l.b()));
                            assertEquals(old.values().get(l.b()),l.values().get(l.a()));
                        }
                    }
                }
            }));
    }
    @Test void binaryBoundaries()throws Exception{
        for(int k=0;k<450;k++){
            int[] a=data(k%40);Arrays.sort(a);int target=rng.nextInt(-12,13);
            String input=Arrays.toString(a)+"\n"+target;
            int lo=0,hi=0;while(lo<a.length&&a[lo]<target)lo++;
            while(hi<a.length&&a[hi]<=target)hi++;
            for(String id:List.of("binary","linear","lower","upper")){
                Trace tr=run(id,input);
                int expected=id.equals("lower")?lo:id.equals("upper")?hi:lo<hi?lo:-1;
                assertEquals(""+expected,tr.result(),input);
                if(id.equals("linear"))continue;
                for(int i=0;i<tr.size();i++){
                    var row=tr.at(i).board().lanes().getFirst();
                    int low=row.lo(), high=row.hi(),cut=id.equals("upper")?hi:lo;
                    assertTrue(low>=0&&low<=cut&&cut<=high&&high<=a.length);
                    if(tr.at(i).op()==Op.READ) assertTrue(row.pointers().get("mid")>=low&&row.pointers().get("mid")<high);
                }
            }
        }
        assertThrows(IllegalArgumentException.class,()->run("binary","3 1 2\n3"));
    }
    @Test void jumpAndReachByShortestPath()throws Exception{
        for(int k=0;k<500;k++){
            int n=rng.nextInt(21);
            int[] a=rng.ints(n,0,5).toArray();
            int[] d=new int[n];Arrays.fill(d,999);
            if(n>0)d[0]=0;
            for(int i=0;i<n;i++)for(int j=i+1;j<n&&j<=i+a[i];j++)d[j]=Math.min(d[j],d[i]+1);
            boolean can=n>0&&d[n-1]<999;
            String input=Arrays.toString(a);
            assertEquals(""+can,run("jump",input).result());
            var tr=run("jump2",input);
            assertEquals(""+(can?d[n-1]:-1),tr.result());
            int prev=0;
            for(int i=0;i<tr.size();i++){
                var f=tr.at(i);
                if(!f.vars().containsKey("ans"))continue;
                int ans=Integer.parseInt(f.vars().get("ans"));
                if(ans!=prev){assertEquals(prev+1,ans);assertEquals(Op.UPDATE_VARIABLE,f.op());}
                prev=ans;
            }
        }
    }
    @Test void temperatureAndReversal()throws Exception{
        for(int i=0;i<240;i++){
            int[] a=data(i%26), wait=new int[a.length];
            List<Integer> reversed=Arrays.stream(a).boxed().toList().reversed();
            assertEquals(reversed.toString(),run("reverse",Arrays.toString(a)).result());
            for(int j=0;j<a.length;j++)for(int k=j+1;k<a.length;k++)if(a[k]>a[j]){wait[j]=k-j;break;}
            Trace tr=run("daily",Arrays.toString(a));
            assertEquals(Arrays.toString(wait),tr.result());
            for(int j=0;j<tr.size();j++){
                var f=tr.at(j);
                if(f.op()!=Op.POP)continue;
                int x=Integer.parseInt(f.vars().get("i")),y=Integer.parseInt(f.vars().get("j"));
                assertEquals(wait[y],x-y);
            }
        }
    }
    @Test void windowsAndPartitions()throws Exception{
        for(int i=0;i<260;i++){
            int n=i%22;
            String s=rng.ints(n,'a','f').collect(StringBuilder::new,StringBuilder::appendCodePoint,StringBuilder::append).toString();
            int best=0;
            for(int j=0;j<n;j++)for(int k=j+1;k<=n;k++)
                if(s.substring(j,k).chars().distinct().count()==k-j)best=Math.max(best,k-j);
            assertEquals(""+best,run("unique",s).result());
            int last=0;
            List<Integer> lengths=new ArrayList<>();
            for(int j=1;j<=n;j++){
                Set<Integer> prefix=s.substring(0,j).chars().boxed().collect(Collectors.toSet());
                if(s.substring(j).chars().noneMatch(prefix::contains)){lengths.add(j-last);last=j;}
            }
            assertEquals(lengths.toString(),run("partition",s).result());
        }
    }
    @Test void prefixRanges()throws Exception{
        for(int j=0;j<150;j++){
            int[] a=data(j%23);
            int lo=rng.nextInt(a.length+1), hi=rng.nextInt(lo,a.length+1);
            long wanted=Arrays.stream(a,lo,hi).asLongStream().sum();
            assertEquals(""+wanted,run("prefix",Arrays.toString(a)+"\n"+lo+" "+hi).result());
            int h=rng.nextInt(1,7), w=rng.nextInt(1,7);int[][] grid=new int[h][];
            for(int i=0;i<h;i++)grid[i]=data(w);
            int top=rng.nextInt(h+1),bottom=rng.nextInt(top,h+1),left=rng.nextInt(w+1),right=rng.nextInt(left,w+1);
            long sum=0;
            for(int r=top;r<bottom;r++)for(int c=left;c<right;c++)sum+=grid[r][c];
            assertEquals(""+sum,run("prefix-grid",Arrays.deepToString(grid)+"\n"+top+" "+left+" "+bottom+" "+right).result());
        }
    }
}