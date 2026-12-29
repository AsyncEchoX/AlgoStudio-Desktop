package cn.algostudio.library;

import java.util.*;
import java.util.stream.*;
import org.junit.jupiter.api.*;
import static org.junit.jupiter.api.Assertions.*;

/** The same question may have several valid outputs or enumerate them in a different order. */
class SolutionComparisonTest {
    private static final Set<Integer> UNORDERED=Set.of(16,35,42,58,70,87,239);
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
                assertTrue(CppCatalog.contains(method.id()) && PythonCatalog.contains(method.id()));
                assertFalse(method.lesson().time().isBlank()||method.lesson().space().isBlank());
            }
        }
        assertEquals(CodeTop.LIMIT,Catalog.all().stream().filter(l->CodeTop.forLesson(l.id()).isPresent()).count());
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
        for(int i=0;i<80;i++)inputs.add(RandomInputs.generate(original.id(),random));
        if(entry.rank()==142||entry.rank()==642)
            inputs.addAll(List.of("-2.5\n-6","0.01\n100","100\n-100","0\n7","-1\n-2147483648"));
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
            }else if(entry.rank()==142||entry.rank()==642){
                // Repeated squaring and recursive multiplication round at different points.
                // Check both against a third computation, including tiny nonzero powers.
                String[] operands=input.split("\\R");
                double x=Double.parseDouble(operands[0]);
                int n=Integer.parseInt(operands[1]);
                double expected=StrictMath.pow(x,n);
                double tolerance=x==0||Math.abs(x)==1||n==0 ? 0 : Math.ulp(expected)*4*Math.abs((long)n);
                for(String answer:List.of(a,b)) {
                    double value=Double.parseDouble(answer);
                    assertTrue(Double.isFinite(value),label);
                    assertEquals(expected,value,tolerance,label);
                }
            }else if(entry.rank()==644){
                int[] params=ints(input);
                for(String answer:List.of(a,b)){
                    assertTrue(answer.startsWith("[")&&answer.endsWith("]"),label);
                    var pair=answer.substring(1,answer.length()-1).split(",");
                    assertEquals(2,pair.length,label);
                    double dx=Double.parseDouble(pair[0])-params[1], dy=Double.parseDouble(pair[1])-params[2];
                    assertTrue(Math.hypot(dx,dy)<=params[0]+1e-9,label);
                }
                assertEquals(a,original.algorithm().run(input).result(),label);
                assertEquals(b,alternate.algorithm().run(input).result(),label);
            }else if(entry.rank()==693){
                int[] params=ints(input);
                for(String answer:List.of(a,b)){
                    int[] p=ints(answer);
                    assertArrayEquals(IntStream.rangeClosed(1,params[0]).toArray(),ordered(p),label);
                    assertEquals(params[1],IntStream.range(1,p.length).map(i->Math.abs(p[i]-p[i-1])).distinct().count(),label);
                }
            }else if(entry.rank()==783){
                for(String answer:List.of(a,b)){
                    assertTrue(answer.startsWith("[") && answer.endsWith("]"),label);
                    var actual=answer.equals("[]") ? new String[0] : answer.substring(1,answer.length()-1).split(", ");
                    int seen=0;
                    var frequencies=new HashMap<String,Integer>();
                    for(String op:input.strip().split("\\s+")){
                        if(op.equals("[]") || op.isEmpty()) continue;
                        if(op.startsWith("+") || op.startsWith("-")){
                            String key=op.substring(1);
                            if(frequencies.merge(key,op.startsWith("+")?1:-1,Integer::sum)==0) frequencies.remove(key);
                        }else{
                            assertTrue(seen<actual.length,label);
                            String key=actual[seen++];
                            if(frequencies.isEmpty()) assertEquals("-",key,label);
                            else{
                                assertTrue(frequencies.containsKey(key),label);
                                assertEquals(op.equals("min")?Collections.min(frequencies.values()):Collections.max(frequencies.values()),frequencies.get(key),label);
                            }
                        }
                    }
                    assertEquals(seen,actual.length,label);
                }
            }else if(entry.rank()==823){
                String[] data=input.split("\\R");
                var dict=Arrays.stream(data[2].split("[\\[\\],，\\s]+")).filter(x->!x.isEmpty()).collect(Collectors.toSet());
                java.util.function.BiPredicate<String,String> adjacent=(x,y)->x.length()==y.length()
                        && IntStream.range(0,x.length()).filter(i->x.charAt(i)!=y.charAt(i)).count()==1;
                Set<String> reached=new HashSet<>(Set.of(data[0]));
                for(int i=0;i<dict.size();i++)for(String word:dict){
                    if(reached.stream().anyMatch(x->adjacent.test(x,word)))reached.add(word);
                }
                for(String answer:List.of(a,b)){
                    if(!reached.contains(data[1])){
                        assertEquals("[]",answer,label);
                    }else{
                        var path=Arrays.stream(answer.split("[\\[\\],\\s]+")).filter(x->!x.isEmpty()).toList();
                        assertFalse(path.isEmpty(),label);
                        assertEquals(data[0],path.getFirst(),label);
                        assertEquals(data[1],path.getLast(),label);
                        for(int i=1;i<path.size();i++){
                            assertTrue(dict.contains(path.get(i)),label);
                            assertTrue(adjacent.test(path.get(i-1),path.get(i)),label);
                        }
                    }
                }
            }else if(entry.rank()==849){
                String[] lines=input.split("\\R");
                Set<String> required=new HashSet<>(List.of(lines[0].strip().split("\\s+")));
                int people=Integer.parseInt(lines[1]);
                List<List<String>> skills=new ArrayList<>();
                for(int i=0;i<people;i++)skills.add(lines[i+2].equals("[]")?List.of():List.of(lines[i+2].strip().split("\\s+")));
                int optimum=people;
                for(int mask=1;mask<(1<<people);mask++){
                    if(Integer.bitCount(mask)>=optimum)continue;
                    Set<String> collected=new HashSet<>();
                    for(int i=0;i<people;i++)if((mask&(1<<i))!=0)collected.addAll(skills.get(i));
                    if(collected.containsAll(required))optimum=Integer.bitCount(mask);
                }
                for(String answer:List.of(a,b)){
                    int[] team=ints(answer);
                    assertEquals(optimum,team.length,label);
                    Set<String> covered=new HashSet<>();
                    int last=-1;
                    for(int index:team){
                        assertTrue(index>last && index<people,label);
                        last=index;
                        covered.addAll(skills.get(index));
                    }
                    assertTrue(covered.containsAll(required),label);
                }
            }else if(entry.rank()==843||entry.rank()==879){
                var vals=new ArrayList<double[]>();
                for(String answer:List.of(a,b)){
                    double[] point=Arrays.stream(answer.split("[\\[\\],\\s]+")).filter(x->!x.isEmpty()).mapToDouble(Double::parseDouble).toArray();
                    assertTrue(Arrays.stream(point).allMatch(Double::isFinite),label);
                    assertTrue(entry.rank()==843?(point.length==0||point.length==2):point.length==5,label);
                    vals.add(point);
                }
                assertArrayEquals(vals.getFirst(),vals.getLast(),1e-6,label);
            }else if(entry.rank()==876){
                String word=input.strip();
                int n=word.length();
                int[][] lengths=new int[n+1][n+1];
                for(int width=1;width<=n;width++){
                    for(int i=0;i+width<=n;i++){
                        int end=i+width, best=width;
                        String raw=word.substring(i,end);
                        for(int j=i+1;j<end;j++){
                            best=Math.min(best,lengths[i][j]+lengths[j][end]);
                            int unit=j-i, k=width/unit;
                            if(k>1 && raw.equals(word.substring(i,j).repeat(k)))
                                best=Math.min(best,2+Integer.toString(k).length()+lengths[i][j]);
                        }
                        lengths[i][end]=best;
                    }
                }
                for(String answer:List.of(a,b)){
                    assertEquals(lengths[0][n],answer.length(),label);
                    if(answer.length()==n)assertEquals(word,answer,label);
                    var outside=new ArrayDeque<String>();
                    var copies=new ArrayDeque<Integer>();
                    String expanded="";
                    for(int p=0;p<answer.length();){
                        char c=answer.charAt(p++);
                        if(c>='a' && c<='z')expanded+=c;
                        else if(c==']'){
                            assertFalse(copies.isEmpty() || expanded.isEmpty(),label);
                            expanded=outside.pop()+expanded.repeat(copies.pop());
                        }else{
                            assertTrue(c>='1' && c<='9',label);
                            int repeat=c-'0';
                            while(p<answer.length() && Character.isDigit(answer.charAt(p))){
                                repeat=10*repeat+answer.charAt(p++)-'0';
                                assertTrue(repeat<=n,label);
                            }
                            assertTrue(repeat>=2 && repeat<=n && p<answer.length() && answer.charAt(p++)=='[',label);
                            copies.push(repeat);
                            outside.push(expanded);
                            expanded="";
                        }
                        assertTrue(expanded.length()<=n,label);
                    }
                    assertTrue(copies.isEmpty(),label);
                    assertEquals(word,expanded,label);
                }
            }else if(entry.rank()==937){
                int[] nums=ints(input);
                int optimum=0;
                for(int mask=1;mask<(1<<nums.length);mask++){
                    if(Integer.bitCount(mask)<=optimum)continue;
                    boolean valid=true;
                    for(int i=0;i<nums.length;i++)if((mask&(1<<i))!=0)
                        for(int j=0;j<i;j++)if((mask&(1<<j))!=0)
                            valid&=nums[i]%nums[j]==0||nums[j]%nums[i]==0;
                    if(valid)optimum=Integer.bitCount(mask);
                }
                for(String answer:List.of(a,b)){
                    int[] subset=ints(answer);
                    assertEquals(optimum,subset.length,label);
                    Set<Integer> available=Arrays.stream(nums).boxed().collect(Collectors.toSet());
                    for(int i=0;i<subset.length;i++){
                        assertTrue(available.remove(subset[i]),label);
                        for(int j=0;j<i;j++)assertTrue(subset[j]<subset[i]&&subset[i]%subset[j]==0,label);
                    }
                }
            }else if(entry.rank()==992){
                double p=Double.parseDouble(a), q=Double.parseDouble(b);
                assertTrue(p>=-1e-9 && p<=1+1e-9 && q>=-1e-9 && q<=1+1e-9,label);
                assertEquals(p,q,1e-9,label);
            }else if(entry.rank()==1090){
                String[] data=input.split("\\R");
                int n=Integer.parseInt(data[0]);
                var banned=Arrays.stream(data[1].split("[\\[\\],，\\s]+")).filter(x->!x.isEmpty()).map(Integer::parseInt).collect(Collectors.toSet());
                var tickets=Arrays.stream(data[2].split("[\\[\\],，\\s]+")).filter(x->!x.isEmpty()).map(Integer::parseInt).toList();
                for(String answer:List.of(a,b)){
                    var values=Arrays.stream(answer.split("[\\[\\],\\s]+")).filter(x->!x.isEmpty()).map(Integer::parseInt).toList();
                    assertEquals(tickets.size(),values.size(),label);
                    Map<Integer,Integer> decoded=new HashMap<>();
                    for(int i=0;i<values.size();i++){
                        Integer value=values.get(i);
                        assertTrue(value>=0&&value<n&&!banned.contains(value),label);
                        assertEquals(value,decoded.computeIfAbsent(tickets.get(i),ignored->value),label);
                    }
                    assertEquals(decoded.size(),new HashSet<>(decoded.values()).size(),label);
                }
            }else if(entry.rank()==1101){
                int n=Integer.parseInt(input.strip());
                for(String answer:List.of(a,b)){
                    int[] p=ints(answer);
                    assertEquals(n,p.length,label);
                    int[] pos=new int[n+1];
                    for(int i=0;i<n;i++){
                        assertTrue(p[i]>=1 && p[i]<=n && pos[p[i]]==0,label);
                        pos[p[i]]=i+1;
                    }
                    for(int i=0;i<n;i++) for(int j=i+2;j<n;j++){
                        int sum=p[i]+p[j];
                        if(sum%2==0) assertFalse(pos[sum/2]>i+1 && pos[sum/2]<j+1,label);
                    }
                }
            }else if(entry.rank()==1125){
                int[] nums=ints(input);
                StringBuilder bits=new StringBuilder();
                for(int x:nums) bits.append(x);
                String s=bits.toString();
                Set<String> valid=new HashSet<>();
                for(int i=0;i<nums.length-2;i++) for(int j=i+2;j<nums.length;j++){
                    var x=new java.math.BigInteger(s.substring(0,i+1),2);
                    var y=new java.math.BigInteger(s.substring(i+1,j),2);
                    var z=new java.math.BigInteger(s.substring(j),2);
                    if(x.equals(y) && y.equals(z))valid.add(Arrays.toString(new int[]{i,j}));
                }
                if(valid.isEmpty())valid.add("[-1, -1]");
                for(String result:List.of(a,b))assertTrue(valid.contains(result),label);
            }else if(entry.rank()==1126){
                int[] caps=ints(input);
                int total=Arrays.stream(caps).sum(), largest=Arrays.stream(caps).max().orElseThrow();
                int rest=total-largest;
                for(String result:List.of(a,b)){
                    assertTrue(result.matches("[abc]+"),label);
                    assertEquals(rest+Math.min(largest,2*(rest+1)),result.length(),label);
                    for(int i=0;i<3;i++){
                        char ch=(char)('a'+i);
                        assertTrue(result.chars().filter(x->x==ch).count()<=caps[i],label);
                        assertFalse(result.contains(String.valueOf(ch).repeat(3)),label);
                    }
                }
            }else if(Set.of(161,180,347,359,445,461,487).contains(entry.rank())){
                for(String result:List.of(a,b))verifyChoice(entry.rank(),input,result,label);
            }else if(UNORDERED.contains(entry.rank())){
                assertEquals(sortedEntries(a),sortedEntries(b),label);
            }else assertEquals(a,b,label);
        }
    }
    private static int[] ints(String s) {
        return java.util.regex.Pattern.compile("-?\\d+").matcher(s).results()
                .mapToInt(m->Integer.parseInt(m.group())).toArray();
    }
    private static int[] ordered(int[] a) {return Arrays.stream(a).sorted().toArray();}

    /** Different answers can be optimal. Validate each answer independently against the problem. */
    private static void verifyChoice(int rank,String input,String result,String label){
        String[] lines=input.split("\\R",-1);
        int[] answer=ints(result);
        switch(rank){
            case 161 -> {
                int n=Integer.parseInt(lines[0]);
                int[] edges=ints(lines[1]);
                boolean[][] reaches=new boolean[n][n];
                for(int i=0;i<edges.length;i+=2) reaches[edges[i+1]][edges[i]]=true;
                for(int k=0;k<n;k++)for(int i=0;i<n;i++)for(int j=0;j<n;j++)
                    reaches[i][j]|=reaches[i][k] && reaches[k][j];
                boolean cycle=IntStream.range(0,n).anyMatch(i->reaches[i][i]);
                if(cycle) {
                    assertEquals("[]",result,label);
                }else{
                    assertArrayEquals(IntStream.range(0,n).toArray(),ordered(answer),label);
                    for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)
                        assertFalse(reaches[answer[j]][answer[i]],label);
                }
            }
            case 180,347 -> {
                assertArrayEquals(ordered(ints(input)),ordered(answer),label);
                int first=rank==180 ? 1 : 0;
                boolean passed=false;
                for(int x:answer){
                    if((x&1)!=first)passed=true;
                    else assertFalse(passed,label);
                }
            }
            case 359 -> {
                int[] freq=new int[26];
                for(char c:input.toCharArray()) freq[c-'a']++;
                if(2*Arrays.stream(freq).max().orElse(0)>input.length()+1) {
                    assertTrue(result.isEmpty(),label);
                } else {
                    assertArrayEquals(input.chars().sorted().toArray(),result.chars().sorted().toArray(),label);
                    for(int i=1;i<result.length();i++)assertNotEquals(result.charAt(i-1),result.charAt(i),label);
                }
            }
            case 445 -> {
                int[] a=ints(lines[0]), b=ints(lines[1]);
                assertArrayEquals(ordered(a),ordered(answer),label);
                int wins=0, optimum=0;
                int[] owner=new int[b.length];
                Arrays.fill(owner,-1);
                for(int i=0;i<a.length;i++){
                    if(answer[i]>b[i])wins++;
                    if(augment(i,a,b,owner,new boolean[b.length]))optimum++;
                }
                assertEquals(optimum,wins,label);
            }
            case 461 -> {
                if(input.equals("\"\""))input="";
                int balance=0,remove=0;
                for(char c:input.toCharArray()){
                    if(c=='(')balance++;
                    if(c==')'){
                        if(balance==0)remove++;
                        else balance--;
                    }
                }
                assertEquals(input.length()-remove-balance,result.length(),label);
                assertEquals(input.replaceAll("[()]",""),result.replaceAll("[()]",""),label);
                int pos=0;
                balance=0;
                for(char c:result.toCharArray()){
                    pos=input.indexOf(c,pos);
                    assertTrue(pos>=0,label);
                    pos++;
                    if(c=='(')balance++;
                    if(c==')')balance--;
                    assertTrue(balance>=0,label);
                }
                assertEquals(0,balance,label);
            }
            case 487 -> {
                int val=Integer.parseInt(lines[1]);
                assertArrayEquals(Arrays.stream(ints(lines[0])).filter(x->x!=val).sorted().toArray(),ordered(answer),label);
            }
            default -> fail(label);
        }
    }
    /** A maximum matching in the comparison graph is an independent oracle for the shuffle. */
    private static boolean augment(int i,int[] a,int[] b,int[] owner,boolean[] visited) {
        for(int j=0;j<b.length;j++) {
            if(visited[j] || a[i]<=b[j])continue;
            visited[j]=true;
            if(owner[j]<0 || augment(owner[j],a,b,owner,visited)){
                owner[j]=i;
                return true;
            }
        }
        return false;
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
