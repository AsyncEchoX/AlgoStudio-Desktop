package cn.algostudio.library;

import java.util.*;
import java.util.stream.*;
import org.junit.jupiter.api.*;
import static org.junit.jupiter.api.Assertions.*;

/** The same question may have several valid outputs or enumerate them in a different order. */
class SolutionComparisonTest {
    private static final Set<Integer> UNORDERED=Set.of(16,35,42,58,70,87);
    @Test void problemToMethodIndexIsOneToMany(){
        var unique=new HashSet<String>();
        for(var entry:CodeTop.all()){
            assertEquals(entry.lessonId(),entry.methods().getFirst().id());
            assertEquals(entry.method(),entry.methods().getFirst().name());
            var names=new HashSet<String>();
            for(var method:entry.methods()){
                assertTrue(unique.add(method.id()),method.id());
                assertTrue(names.add(method.name()),entry.key()+" "+method.name());
                assertEquals(entry,CodeTop.forProblem(method.id()).orElseThrow());
                assertEquals(entry.preferred(method.id()),CodeTop.forLesson(method.id()).isPresent());
                assertEquals(entry.lesson().slug(),method.lesson().slug());
                assertTrue(CppCatalog.contains(method.id()));
                assertFalse(method.lesson().time().isBlank()||method.lesson().space().isBlank());
            }
        }
        assertEquals(100,Catalog.all().stream().filter(l->CodeTop.forLesson(l.id()).isPresent()).count());
    }

    @Test void everyMultiplicationMethodSupportsTheFullDigitLimit()throws Exception {
        String x="9".repeat(200),y="8123".repeat(50);
        String product=new java.math.BigInteger(x).multiply(new java.math.BigInteger(y)).toString();
        for(var method:CodeTop.all().get(49).methods()){
            var trace=method.lesson().algorithm().run(x+"\n"+y);
            assertEquals(product,trace.result(),method.id());
            assertTrue(trace.size()<24000);
        }
    }
    @Test void morrisThreadsAreAlwaysRemovedEvenAfterABstViolation()throws Exception{
        for(var id:List.of("bst-morris","preorder-morris","inorder-morris","sum-root-numbers")){
            var lesson=Catalog.get(id);
            String data="5 3 7 4 1 2 9";
            var t=lesson.algorithm().run(data);
            if(id.equals("bst-morris"))assertEquals("false",t.result());
            var snapshots=IntStream.range(0,t.size()).mapToObj(i->t.at(i).board().networks().getFirst()
                    .edges().stream().map(e->e.from()+"/"+e.label()+"/"+e.to()).collect(Collectors.toSet())).toList();
            var original=snapshots.getFirst();
            assertEquals(6,original.size());
            assertTrue(snapshots.stream().anyMatch(x->x.size()>6),id);
            assertTrue(snapshots.stream().allMatch(x->x.containsAll(original)),id);
            assertEquals(original,snapshots.getLast(),id);
        }
    }

    @Test void bothRejectionSamplersAreUniformOnEveryAcceptedPair()throws Exception{
        var basic=Catalog.get("rand10-basic").algorithm();
        var group=Catalog.get("rand10-bits").algorithm();
        int[] a=new int[10],b=new int[10];
        for(int row=1;row<=7;row++)for(int col=1;col<=7;col++){
            String pair=row+" "+col;
            if(7*(row-1)+col<=40){
                String ans=basic.run(pair).result();
                assertEquals(ans,basic.run("7 6 7 7 "+pair).result());
                a[Integer.parseInt(ans)-1]++;
            }else assertEquals("1",basic.run(pair+" 1 1").result());
            if(row<=6&&col<=5){
                String ans=group.run(pair).result();
                assertEquals(ans,group.run("7 7 "+row+" 6 7 "+col).result());
                b[Integer.parseInt(ans)-1]++;
            }else if(row==7)assertEquals(group.run(col+" 1 1").result(),group.run(pair+" 1 1").result());
            else assertEquals(group.run(row+" 1").result(),group.run(pair+" 1").result());
        }
        assertTrue(Arrays.stream(a).allMatch(x->x==4));
        assertTrue(Arrays.stream(b).allMatch(x->x==3));
        for(var which:List.of(basic,group))
            assertThrows(IllegalArgumentException.class,()->which.run("7 ".repeat(128)));
    }

    @Test void longerInputsStayReplayableAndValidateEdges()throws Exception{
        String m=String.join(";",Collections.nCopies(16,"1 ".repeat(16).strip()));
        for(var method:CodeTop.all().get(66).methods())assertEquals("256",method.lesson().algorithm().run(m).result());
        for(var method:CodeTop.all().get(52).methods()){
            var run=method.lesson().algorithm();
            assertEquals("",run.run("a".repeat(128)+"\nb").result());
            assertEquals("a".repeat(128),run.run("a".repeat(128)+"\n"+"a".repeat(128)).result());
        }
        for(var method:CodeTop.all().get(55).methods()){
            for(String bad:List.of("1 1\n1 1","1 2\n2 3","1 2 3\n3 1 2","1 2\n2"))
                assertThrows(IllegalArgumentException.class,()->method.lesson().algorithm().run(bad),method.id());
        }
        for(var method:CodeTop.all().get(63).methods())
            assertEquals("[-2147483648, -2147483648, 2147483647, 2147483647]",method.lesson().algorithm()
                .run("2147483647 -2147483648 -2147483648 min pop min pop top min").result(),method.id());
    }
    @TestFactory Stream<DynamicTest> sameInputsAcrossMethods(){
        return CodeTop.all().stream().filter(e->e.rank()!=68).flatMap(e->e.methods().stream()
                .filter(m->!m.id().equals(e.originalId()))
                .map(m->DynamicTest.dynamicTest(e.rank()+" "+m.id(),()->check(e,m))));
    }
    private static void check(CodeTop.Entry entry,CodeTop.Method method)throws Exception {
        var original=Catalog.get(entry.originalId());
        var alternate=method.lesson();
        var random=new Random(20261227L+entry.rank()*503);
        var inputs=new LinkedHashSet<String>();
        original.examples().forEach(x->inputs.add(x.input()));
        alternate.examples().forEach(x->inputs.add(x.input()));
        for(int i=0;i<48;i++)inputs.add(RandomInputs.generate(original.id(),random));
        for(String input:inputs){
            String label=entry.key()+" "+method.id()+" input "+input.replace('\n','|');
            String a=assertDoesNotThrow(()->original.algorithm().run(input).result(),label);
            String b=assertDoesNotThrow(()->alternate.algorithm().run(input).result(),label);
            if(entry.rank()==86){
                var h=Arrays.stream(input.replaceAll("[\\[\\],，]"," ").strip().split("\\s+")).mapToInt(Integer::parseInt).toArray();
                for(String answer:List.of(a,b)){
                    int k=Integer.parseInt(answer);
                    assertTrue(k>=0&&k<h.length&&(k==0||h[k-1]<h[k])&&(k==h.length-1||h[k+1]<h[k]),label);
                }
            }else if(UNORDERED.contains(entry.rank())){
                assertEquals(sortedEntries(a),sortedEntries(b),label);
            }else assertEquals(a,b,label);
        }
    }
    /** Preserve multiplicity and order within a path. Only outer permutations are immaterial. */
    private static List<String> sortedEntries(String list){
        assertTrue(list.startsWith("[")&&list.endsWith("]"));
        var items=new ArrayList<String>();
        int depth=0,first=1;
        for(int i=1;i<list.length()-1;i++){
            char c=list.charAt(i);
            if(c=='[')depth++;
            if(c==']')depth--;
            if(c==','&&depth==0){items.add(list.substring(first,i).strip());first=i+1;}
        }
        if(first<list.length()-1)items.add(list.substring(first,list.length()-1).strip());
        assertEquals(0,depth);
        Collections.sort(items);
        return items;
    }
}
