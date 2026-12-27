package cn.algostudio.library;

import cn.algostudio.core.*;
import java.util.*;
import java.util.stream.*;
import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.*;

/** Seeded brute-force or standard-library oracles. No use of student code to predict an answer. */
class ArrayReferenceTest {
    static final int MIN=Integer.MIN_VALUE,MAX=Integer.MAX_VALUE;
    private final Random r=new Random(0x6C41B3);
    private final int rounds=135;
    private int[] generate(int n){
        int[] a=r.ints(n,-6,8).toArray();
        if(n>=1&&r.nextBoolean())a[0]=r.nextBoolean()?MIN:MAX;
        if(n>=2&&r.nextInt(3)==0)a[1]=MAX;
        return a;
    }
    static String arr(int[] a){return Arrays.toString(a);}
    static String words(String s){return s.isEmpty()?"\"\"":s;}
    static void check(String id,String input,Object expected)throws Exception{
        Trace t=Catalog.get(id).algorithm().run(input);
        String answer=String.valueOf(expected);
        String where=id+" "+input.replace('\n','|');
        assertEquals(answer,t.result(),where);
        assertEquals(answer,t.last().vars().get("结果"),where);
        assertEquals(Op.OUTPUT,t.last().op(),where);
    }
    @Test void differencesAndRank()throws Exception{
        for(int pass=0;pass<rounds;pass++){
            int n=pass%15;
            int[] src=generate(n);long[] work=Arrays.stream(src).asLongStream().toArray();
            var scripts=new ArrayList<String>();
            for(int changes=pass%8;changes>0;--changes){
                int l=r.nextInt(n+1),hi=l+r.nextInt(n-l+1);
                int d=changes%3==1?r.nextInt():r.nextInt(13)-6;
                for(int j=l;j<hi;j++)work[j]+=d;
                scripts.add(l+" "+hi+" "+d);
            }
            check("difference",arr(src)+"\n"+(scripts.isEmpty()?"[]":String.join(";",scripts)),Arrays.toString(work));
            int[] ranks=new int[n];
            for(int i=0;i<n;++i){
                int x=src[i];
                ranks[i]=1+(int)Arrays.stream(src).filter(y->y<x).distinct().count();
            }
            check("compress",arr(src),arr(ranks));
        }
    }
    @Test void sums()throws Exception{
        for(int pass=0;pass<rounds;pass++){
            int[] a=generate(pass%15);
            int target=pass%10==3?MIN:pass%10==5?MAX:r.nextInt(-8,9);
            int twoI=-1,twoJ=-1,count=0;
            Set<List<Integer>> triples=new TreeSet<>(Comparator.<List<Integer>>comparingInt(x->x.get(0))
                    .thenComparingInt(x->x.get(1)).thenComparingInt(x->x.get(2)));
            for(int i=0;i<a.length;i++){
                for(int j=0;j<i;j++){
                    if(twoI<0&&(long)a[j]+a[i]==target){twoI=i;twoJ=j;}
                    for(int k=0;k<j;k++)
                        if((long)a[k]+a[j]+a[i]==0)triples.add(Stream.of(a[k],a[j],a[i]).sorted().toList());
                }
                long sum=0;
                for(int j=i;j<a.length;j++)if((sum+=a[j])==target)count++;
            }
            check("subarray-k",arr(a)+"\n"+target,count);
            check("two-sum",arr(a)+"\n"+target,twoI<0?List.of():List.of(twoJ,twoI));
            check("three-sum",arr(a),triples);
        }
    }
    @Test void inPlaceAndSets()throws Exception{
        for(int pass=0;pass<rounds;pass++){
            int n=pass%27;
            int[] a=generate(n);
            var nonZero=Arrays.stream(a).filter(x->x!=0).toArray();
            check("move-zero",arr(a),arr(Arrays.copyOf(nonZero,n)));
            int k=pass%7==0?MAX:r.nextInt(100);
            var rot=Arrays.stream(a).boxed().collect(Collectors.toCollection(ArrayList::new));
            Collections.rotate(rot,k);
            check("rotate",arr(a)+"\n"+k,rot);
            var unique=Arrays.stream(a).sorted().distinct().boxed().toList();
            int missing=1;
            while(unique.contains(missing))missing++;
            check("first-missing",arr(a),missing);
            int longest=0,length=0;
            for(int i=0;i<unique.size();i++){
                length=i>0&&(long)unique.get(i-1)+1==unique.get(i)?length+1:1;
                longest=Math.max(longest,length);
            }
            check("longest-sequence",arr(a),longest);
            Arrays.sort(a);
            check("dedup",arr(a),unique);
            int[] small=r.ints(pass%12,-4,5).toArray();
            long[] products=new long[small.length];
            for(int i=0;i<products.length;i++){
                products[i]=1L;
                for(int j=0;j<products.length;j++)if(j!=i)products[i]*=small[j];
            }
            check("product-except",arr(small),Arrays.toString(products));
        }
    }
    @Test void water()throws Exception{
        for(int pass=0;pass<rounds;pass++){
            int[] h=r.ints(pass%21,0,11).toArray();
            if(pass%4==0&&h.length>0)h[0]=h[h.length-1]=MAX;
            long rain=0,area=0;
            for(int i=0;i<h.length;i++){
                int left=0,right=0;
                for(int j=0;j<=i;j++)left=Math.max(left,h[j]);
                for(int j=i;j<h.length;j++){
                    right=Math.max(right,h[j]);
                    area=Math.max(area,(long)Math.min(h[i],h[j])*(j-i));
                }
                rain+=Math.min(left,right)-h[i];
            }
            check("rain",arr(h),rain);check("container",arr(h),area);
        }
    }
    @Test void orderedInput()throws Exception{
        for(int pass=0;pass<rounds;pass++){
            int[] a=generate(pass%15),b=generate((pass*11)%19);Arrays.sort(a);Arrays.sort(b);
            int[] merged=IntStream.concat(Arrays.stream(a),Arrays.stream(b)).sorted().toArray();
            String pair=arr(a)+"\n"+arr(b);
            check("merge-arrays",pair,arr(merged));
            int n=merged.length;
            if(n>0)check("median-two",pair,((long)merged[(n-1)/2]+merged[n/2])/2.0);
            int t=a.length==0||r.nextBoolean()?r.nextInt(-7,9):a[r.nextInt(a.length)];
            List<Integer> all=Arrays.stream(a).boxed().toList();
            check("range-search",arr(a)+"\n"+t,List.of(all.indexOf(t),all.lastIndexOf(t)));
            var values=new ArrayList<>(new TreeSet<>(all));
            Collections.rotate(values,r.nextInt(100));
            check("rotated",values+"\n"+t,values.indexOf(t));
            if(!values.isEmpty())check("rotated-min",values.toString(),Collections.min(values));
        }
    }
    private String word(String alphabet,int n){
        StringBuilder text=new StringBuilder();
        for(int i=0;i<n;i++)text.append(alphabet.charAt(r.nextInt(alphabet.length())));
        return text.toString();
    }
    @Test void text()throws Exception{
        for(int pass=0;pass<rounds;pass++){
            String s=word("ab我中文",pass%24),p=word("ab我中文",pass%9);
            if(pass%2==0)s+=p+word("ab",2);
            check("kmp",words(s)+"\n"+words(p),s.indexOf(p));
            List<String> data=new ArrayList<>();
            var groups=new LinkedHashMap<String,List<String>>();
            for(int i=0;i<pass%17;i++){
                String w=word("aabc",r.nextInt(6));data.add(words(w));
                char[] chars=w.toCharArray();Arrays.sort(chars);
                groups.computeIfAbsent(new String(chars),x->new ArrayList<>()).add(w);
            }
            check("group-anagrams",data.isEmpty()?"[]":String.join(" ",data),groups.values());
        }
        check("kmp","早🌲安🌲🌲\n🌲🌲",4);
        check("kmp","a".repeat(120)+"b\n"+"a".repeat(56)+"b",64);
    }
    @Test void invalidInputs(){
        for(var e:Map.of("difference","1 2\n0 3 2","three-sum","1 ".repeat(37),"container","2 -1 2",
                "range-search","2 1\n1","merge-arrays","3 2\n0","product-except","2147483647 2147483647 2147483647 6",
                "rotated","2 1 3\n2","rotated-min","[]","group-anagrams","Ab","median-two","[]\n[]").entrySet())
            assertThrows(IllegalArgumentException.class,()->Catalog.get(e.getKey()).algorithm().run(e.getValue()),e.getKey());
    }
}
