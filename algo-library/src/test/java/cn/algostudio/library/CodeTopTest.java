package cn.algostudio.library;

import cn.algostudio.core.*;
import org.junit.jupiter.api.*;
import java.math.BigInteger;
import java.util.*;
import java.util.regex.Pattern;
import java.util.stream.Stream;
import static org.junit.jupiter.api.Assertions.*;

/** Deliberately uses independent references (e.g. DP for the suffix automaton, BFS for in-place DFS). */
class CodeTopTest {
    private static final String KEYS =
            "3,146,206,215,25,15,53,5,补充题4,200,21,102,33,88,1,"+
            "46,20,121,300,92,103,236,23,54,143,141,56,415,72,42,"+
            "1143,160,19,82,93,124,4,142,165,239,199,22,704,32,69,"+
            "148,94,232,31,43,322,70,76,8,2,105,41,78,151,34,"+
            "394,剑指 Offer 22,129,155,128,101,695,470,64,39,152,104,122,110,221,"+
            "234,179,560,14,48,240,662,98,144,543,162,113,62,198,209,"+
            "24,139,112,207,718,227,83,283,226,169,739,补充题6,468,79,297,"+
            "11,153,138,224,47,460,55,剑指 Offer 26,123,402,16,40,剑指 Offer 51,136,61,"+
            "补充题5,74,329,75,剑指 Offer 09,442,518,498,补充题1,补充题23,347,114,26,剑指 Offer 36,958,"+
            "135,7,125,572,208,91,50,213,440,59,145,45,445,10,剑指 Offer 40,"+
            "287,450,剑指 Offer 54,295,剑指 Offer 42,678,剑指 Offer 10- I,516,剑指 Offer 10- II,225,210,120,328,补充题2,剑指 Offer 04,"+
            "97,189,106,384,9,230,44,96,剑指 Offer 62,85,416,679,611,887,剑指 Offer 21,"+
            "1004,400,316,17,395,253,63,673,378,51,134,692,84,344,494,"+
            "264,补充题9,剑指 Offer 29,剑指 Offer 27,528,1044,12,647,279,71,670,面试题 02.05,349,剑指 Offer 39,补充题14,"+
            "18,343,111,443,503,面试题 17.14,86,763,剑指 Offer 61,剑指 Offer 52,80,115,剑指 Offer 03,380,1444,"+
            "509,459,168,1047,154,1262,902,面试题 17.24,260,191,337,剑指 Offer 45,6,剑指 Offer 34,37,"+
            "567,556,862,剑指 Offer 53 - I,410,525,补充题22,108,242,622,剑指 Offer 48,301,426,222,剑指 Offer 11,"+
            "49,257,188,130,剑指 Offer 33,863,674,167,100,557,438,107,150,235,977,"+
            "77,268,437,306,354,233,946,386,523,994,540,238,706,204,13,"+
            "131,剑指 Offer 32 - III,876,554,912,974,面试题 01.06,435,340,680,109,617,剑指 Offer 24,面试题 08.06,面试题 10.03,"+
            "1095,剑指 Offer 35,698,29,628,68,166,735,164,60,312,334,1556,172,752,"+
            "547,28,剑指 Offer 31,剑指 Offer 07,剑指 Offer 50,452,面试题 16.25,127,581,99,137,845,772,836,486,"+
            "658,202,315,1312,407,补充题21,剑指 Offer 38,剑指 Offer 46,面试题 08.12,171,面试题 01.07,117,1206,133,986,"+
            "剑指 Offer 57 - II,905,36,118,73,456,907,149,429,889,30,140,1074,767,剑指 Offer 60,"+
            "252,875,57,392,409,451,剑指 Offer 43,223,67,剑指 Offer 12,剑指 Offer 14- I,405,补充题8,530,726,"+
            "231,273,321,381,补充题13,722,895,852,补充题17,1293,1171,159,剑指 Offer 65,701,424,"+
            "373,781,1658,1013,480,1146,716,454,918,35,补充题20,214,559,173,补充题24,"+
            "剑指 Offer 59 - I,593,325,1011,1049,1288,714,237,面试题 16.06,1027,剑指 Offer 17,421,补充题7,1233,面试题 02.02,"+
            "1280,350,119,补充题3,703,剑指 Offer 25,1109,剑指 Offer 41,1438,补充题12,992,694,621,147,212,"+
            "1493,309,89,1339,187,241,331,873,382,870,652,376,877,365,915,"+
            "786,剑指 Offer 63,1423,256,1120,274,1235,1091,1002,263,1249,1254,90,976,983,"+
            "369,738,463,687,632,814,399,52,633,820,1209,补充题11,132,205,387,"+
            "539,311,473,796,面试题 08.02,1424,27,1325,面试题 01.05,303,393,面试题 08.05,513,785,1031,"+
            "剑指 Offer 15,剑指 Offer 59 - II,428,剑指 Offer 58 - I,404,"+
            "449,1353,剑指 Offer 19,剑指 Offer 53 - II,229,1186,1129,713,310,423";

    @Test void snapshotAndPreferredAlgorithms() {
        int[] expectedFrequency={
                1235,973,766,610,543,499,382,367,361,339,337,334,325,308,308,307,303,284,278,276,273,273,266,263,260,
                259,251,246,210,203,203,203,191,188,188,187,175,173,167,162,161,154,153,151,150,149,144,143,137,136,
                136,136,136,135,133,118,116,108,107,104,103,103,100,99,98,98,97,97,97,96,92,92,91,90,89,
                88,86,85,85,85,85,84,84,84,83,80,78,78,77,74,73,72,72,71,71,70,69,68,68,68,
                65,64,62,61,60,59,59,59,58,58,58,57,56,56,55,55,55,54,53,51,50,49,49,49,48,
                48,48,48,47,47,47,47,47,47,47,45,45,44,43,43,43,43,42,42,42,42,40,40,40,40,
                39,39,39,38,38,37,37,37,37,36,35,35,35,35,35,34,34,34,33,33,33,32,32,32,31,
                31,30,30,30,30,29,29,28,28,28,28,28,28,27,27,27,26,26,25,25,25,25,25,25,24,
                24,24,24,24,24,24,24,24,24,24,23,23,23,23,22,22,22,22,22,22,21,21,21,21,21,
                21,21,21,21,20,20,20,20,20,20,20,20,20,20,20,20,20,19,19,19,18,18,18,18,18,
                18,18,18,18,18,17,17,17,17,17,17,17,17,17,17,16,16,16,16,16,16,16,15,15,15,
                15,15,15,15,15,15,15,15,15,15,15,15,15,15,14,14,14,14,14,14,14,14,14,14,14,
                14,14,13,13,13,13,13,13,13,13,13,13,13,13,13,13,13,13,13,12,12,12,12,12,12,
                12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,11,11,11,11,11,11,11,11,11,11,
                11,11,11,11,10,10,10,10,10,10,10,10,10,10,10,10,10,10,10,10,10,10,10,9,9,
                9,9,9,9,9,9,9,9,9,9,9,9,9,9,8,8,8,8,8,8,8,8,8,8,8,
                8,8,8,8,8,8,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,
                7,7,7,7,7,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,
                6,6,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,
                5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,
                5,5,5,5,4,4,4,4,4,4};
        assertArrayEquals(expectedFrequency,CodeTop.all().stream().limit(expectedFrequency.length).mapToInt(CodeTop.Entry::frequency).toArray());
        assertEquals(Arrays.asList(KEYS.split(",")),CodeTop.all().stream().limit(expectedFrequency.length).map(CodeTop.Entry::key).toList());
        var source=Catalog.read("codetop-20261229.tsv").lines().skip(1).map(row->row.split("\t",-1)).toList();
        assertEquals(1160,source.size());
        var aliases=new HashMap<Integer,String[]>();
        Catalog.read("codetop-link-aliases.tsv").lines().skip(1).forEach(line->{
            String[] mapping=line.split("\t");
            int rank=Integer.parseInt(mapping[0]);
            assertEquals(source.get(rank-1)[1],mapping[1]);
            assertEquals(source.get(rank-1)[5],mapping[2]);
            assertNull(aliases.put(rank,mapping));
        });
        assertTrue(CodeTop.LIMIT>=expectedFrequency.length&&CodeTop.LIMIT<=source.size());
        var seen=new HashSet<String>();
        int[] added=new int[3];
        for(var e:CodeTop.all()){
            assertTrue(seen.add(e.lessonId()));
            assertTrue(e.matchesTitle(e.title())&&e.matchesTitle(e.sourceTitle()));
            assertTrue(e.keywords().contains(e.sourceTitle()));
            assertTrue(e.matchesTitle(e.sourceTitle().replace(" ","").toLowerCase(Locale.ROOT)));
            assertEquals(seen.size(),e.rank());
            var row=source.get(e.rank()-1);
            assertEquals(row[1],e.key());
            assertEquals(Integer.parseInt(row[2]),e.difficulty());
            assertEquals(Integer.parseInt(row[3]),e.frequency());
            assertEquals(row[4],e.sourceTitle());
            String[] mapping=aliases.get(e.rank());
            String slug=mapping==null?row[5]:mapping[4];
            if(!slug.equals("-"))assertEquals(slug,e.lesson().slug(),e.key());
            if(mapping!=null)assertEquals(mapping[3],Problem.of(e.lesson()).code(),e.key());
            assertEquals(e,CodeTop.forProblem(e.lessonId()).orElseThrow());
            assertTrue(e.methods().size()>=2&&e.rationale().length()>=20,e.key());
            assertTrue(e.rationale().endsWith("。")&&e.rationale().indexOf('\t')<0,e.key());
            assertTrue(e.preferred(e.lessonId()));
            assertTrue(e.description(e.lessonId()).contains(e.method())&&e.badge().contains(e.frequency()+" 次"));
            var j=e.lesson();
            var c=CppCatalog.get(e.lessonId());
            assertFalse(j.template().isBlank()||c.template().isBlank());
            assertEquals(j.examples(),c.examples());
            assertEquals(Problem.of(j).url(),Problem.of(c).url());
            assertTrue(Problem.of(j).url().matches("https://leetcode[.]cn/problems/[A-Za-z0-9-]+/"));
            if(e.added())added[e.difficulty()-1]++;
        }
        assertArrayEquals(new int[]{127,303,80},levels(CodeTop.all().subList(0,510)));
        assertEquals(CodeTop.LIMIT,CodeTop.all().size());
        assertArrayEquals(new int[]{126,295,79},levels(CodeTop.top500()));
        assertEquals(CodeTop.all().subList(0,500),CodeTop.top500());
        assertEquals("449",CodeTop.atRank(501).orElseThrow().key());
        assertEquals("LCR 137",Problem.of(CodeTop.atRank(503).orElseThrow().lesson()).code());
        assertEquals("LCR 173",Problem.of(CodeTop.atRank(504).orElseThrow().lesson()).code());
        assertEquals("LCP 18",Problem.of(CodeTop.atRank(703).orElseThrow().lesson()).code());
        assertEquals(100,CodeTop.top100().size());
        assertEquals(300,CodeTop.top300().size());
        assertEquals(70,CodeTop.top500().stream().map(CodeTop.Entry::category).distinct().count());
        assertTrue(CodeTop.atRank(0).isEmpty()&&CodeTop.atRank(CodeTop.LIMIT+1).isEmpty());
        for (var e:CodeTop.all()) {
            assertSame(e,CodeTop.atRank(e.rank()).orElseThrow());
            if (e.rank()<=100) assertSame(e,CodeTop.top100().get(e.rank()-1));
            if (e.rank()<=300) assertSame(e,CodeTop.top300().get(e.rank()-1));
            if (e.key().chars().allMatch(Character::isDigit)) {
                var target=Problem.of(e.lesson());
                if (e.rank()==908) {
                    assertEquals("1485",e.key());
                    assertEquals("1484",target.code());
                    assertEquals("group-sold-products-by-the-date",target.slug());
                    assertTrue(Catalog.byNumber(1485).isEmpty());
                    assertEquals("1485",CodeTopFrequency.of(e.lessonId()).key());
                } else assertEquals(e.key(),target.code(),e.key());
                var real=Catalog.byNumber(Integer.parseInt(target.code())).orElseThrow();
                assertEquals(e,CodeTop.forProblem(real.id()).orElseThrow(),e.key());
            }
        }
        assertArrayEquals(new int[]{29,61,10},levels(CodeTop.top100()));
        assertArrayEquals(new int[]{80,180,40},levels(CodeTop.top300()));
        assertEquals(279,CodeTop.top100().stream().mapToInt(e->e.methods().size()).sum());
        assertEquals(697,CodeTop.top300().stream().mapToInt(e->e.methods().size()).sum());
        assertEquals(1108,CodeTop.top500().stream().mapToInt(e->e.methods().size()).sum());
        assertEquals(1128,CodeTop.all().subList(0,510).stream().mapToInt(e->e.methods().size()).sum());
        assertEquals("最长上升子序列", CodeTop.all().get(18).sourceTitle());
        assertTrue(CodeTop.all().get(18).matchesTitle("最长递增子序列"));
        assertTrue(CodeTop.all().get(1).matchesTitle("lru　缓存机制"));
        assertTrue(CodeTop.all().get(22).matchesTitle("合并 K 个排序链表"));
        assertEquals(27140,CodeTop.top500().stream().mapToInt(CodeTop.Entry::frequency).sum());
        assertEquals(CodeTop.LIMIT,CodeTop.all().stream().map(CodeTop.Entry::rationale).distinct().count());
        assertArrayEquals(new int[]{7,19,0},added);
        assertEquals("LCR 140",Problem.of(CodeTop.all().get(61).lesson()).code());
        assertEquals("lian-biao-zhong-dao-shu-di-kge-jie-dian-lcof",CodeTop.all().get(61).lesson().slug());
        assertEquals("quick",CodeTop.all().get(8).lessonId());
        assertEquals("rob-opt",CodeTop.all().get(88).lessonId());
        for(String id:List.of("kth-largest-heap","window-slow","rob-rec","rob","rob-memo")){
            var e=CodeTop.forProblem(id).orElseThrow();
            assertFalse(e.preferred(id));
            assertEquals(e.lesson().slug(),Catalog.get(id).slug());
            assertTrue(CodeTop.forLesson(id).isEmpty());
        }
        assertEquals(101,CodeTop.forProblem("daily").orElseThrow().rank());
        assertEquals("LCR 184",Problem.of(CodeTop.atRank(497).orElseThrow().lesson()).code());
        assertEquals("面试题 08.05",Problem.of(CodeTop.atRank(492).orElseThrow().lesson()).code());
        assertEquals("面试题 04.06",Problem.of(CodeTop.atRank(430).orElseThrow().lesson()).code());
        assertEquals("面试题 03.05",Problem.of(CodeTop.atRank(405).orElseThrow().lesson()).code());
        for(String id:List.of("linear","upper","bubble","selection","lower"))
            assertTrue(CodeTop.forProblem(id).isEmpty(),"Unrelated task "+id);
    }

    private static int[] levels(List<CodeTop.Entry> items) {
        int[] counts=new int[3];
        for (var e:items) counts[e.difficulty()-1]++;
        return counts;
    }

    @Test void methodSpecificPreparation() {
        for(var item:CodeTop.all()) {
            var notes = new HashSet<String>();
            for(var method:item.methods()) {
                String id=method.id();
                for(Language language:Language.values()) {
                    var lesson=Catalog.get(id,language);
                    var text=lesson.prerequisite();
                    assertFalse(lesson.scenario().contains(lesson.principle()), id+" "+language+" scenario");
                    assertFalse(lesson.variables().contains(lesson.principle()), id+" "+language+" variables");
                    assertFalse(lesson.pitch().contains(lesson.principle()), id+" "+language+" pitch");
                    assertFalse(text.startsWith("先手算第一个样例") || text.contains("中常用的数据表示。"), id);
                    assertFalse(text.isBlank(), id);
                }
                assertTrue(notes.add(Catalog.get(id).prerequisite()), id);
            }
        }
    }

    @Test void sharedImplementationsKeepSeparateProblemsAndIdenticalCode() {
        int linkedInFirst510=0;
        for(var lesson:Catalog.all()) {
            String ref=TeachingSource.of(lesson.id());
            if(ref.equals(lesson.id()))continue;
            var a=CodeTop.forProblem(lesson.id()).orElseThrow();
            var b=CodeTop.forProblem(ref).orElseThrow();
            if(a.rank()<=510)linkedInFirst510++;
            assertNotEquals(a.rank(),b.rank());
            assertNotEquals(a.key(),b.key());
            for(Language language:Language.values()) {
                var first=Catalog.get(lesson.id(),language);
                var second=Catalog.get(ref,language);
                assertEquals(second.solution(),first.solution(),lesson.id());
                assertEquals(second.template(),first.template(),lesson.id());
                assertEquals(second.variables(),first.variables(),lesson.id());
                assertEquals(second.format(),first.format(),lesson.id());
            }
        }
        assertEquals(74,linkedInFirst510);
    }

    @TestFactory Stream<DynamicTest> independentReferences(){
        return CodeTop.all().stream().filter(CodeTop.Entry::added).map(item->
            DynamicTest.dynamicTest(item.lessonId(),()->{
                var rng=new Random(20261227L+item.rank());
                for(int i=0;i<100;i++)verify(item.originalId(),RandomInputs.generate(item.originalId(),rng));
            }));
    }

    private static String[] words(String s) {
        return s.equals("[]")?new String[0]:s.strip().split("\\s+");
    }
    private static List<Integer> numbers(String s) {
        return new ArrayList<>(Arrays.stream(words(s)).map(Integer::valueOf).toList());
    }
    private static void verify(String id,String input)throws Exception {
        Trace t=Catalog.get(id).algorithm().run(input);
        String actual=t.result(), msg=id+" input "+input;
        String[] lines=input.split("\\R",-1);
        String s=lines[0];
        if(id.equals("find-peak")){
            var a=numbers(s);
            int k=Integer.parseInt(actual);
            assertTrue(k>=0&&k<a.size()&&(k==0||a.get(k)>a.get(k-1))&&
                    (k+1==a.size()||a.get(k)>a.get(k+1)),msg);
            return;
        }
        Object expected=switch(id){
            case "add-strings" -> new BigInteger(s).add(new BigInteger(lines[1]));
            case "multiply-strings" -> new BigInteger(s).multiply(new BigInteger(lines[1]));
            case "integer-sqrt" -> (int)Math.sqrt(Integer.parseInt(s));
            case "common-prefix" -> {
                String[] a=words(s); Arrays.sort(a);
                String prefix=a[0];
                while(!a[a.length-1].startsWith(prefix))prefix=prefix.substring(0,prefix.length()-1);
                yield prefix;
            }
            case "reverse-words" -> {
                List<String> w=Arrays.asList(words(s));Collections.reverse(w);yield String.join(" ",w);
            }
            case "parse-int" -> {
                var m=Pattern.compile("^ *([+-]?[0-9]+)").matcher(s);
                yield m.find()?new BigInteger(m.group(1)).max(BigInteger.valueOf(Integer.MIN_VALUE))
                        .min(BigInteger.valueOf(Integer.MAX_VALUE)):BigInteger.ZERO;
            }
            case "compare-version" -> compareVersions(s,lines[1]);
            case "calculator-ii" -> evaluate(s);
            case "restore-ip" -> addresses(s);
            case "largest-number" -> {
                String[] a=words(s);
                Arrays.sort(a,(x,y)->(y+x).compareTo(x+y));
                yield a[0].equals("0")?"0":String.join("",a);
            }
            case "repeated-subarray" -> longestBlock(numbers(s),numbers(lines[1]));
            case "maximal-square" -> square(words(s));
            case "max-island" -> area(s);
            case "two-stack-queue" -> queue(words(s));
            case "rand10" -> byStages(numbers(s));
            case "reverse-between" -> {
                var a=numbers(s);var p=numbers(lines[1]);
                Collections.reverse(a.subList(p.get(0)-1,p.get(1)));yield a;
            }
            case "dedup-list","dedup-list-all" -> {
                var a=numbers(s);
                yield a.stream().distinct().filter(x->id.equals("dedup-list")||Collections.frequency(a,x)==1).toList();
            }
            case "reorder-list" -> {
                var rest=new ArrayDeque<>(numbers(s));var out=new ArrayList<Integer>();
                while(!rest.isEmpty())out.add(out.size()%2==0?rest.removeFirst():rest.removeLast());
                yield out;
            }
            case "kth-from-end" -> {
                var a=numbers(s);yield a.get(a.size()-Integer.parseInt(lines[1]));
            }
            case "balanced-tree","zigzag-level","tree-width","sum-root-numbers","path-sum-list" ->
                referenceTree(id,lines,t);
            default -> throw new AssertionError("Missing reference "+id);
        };
        assertEquals(expected.toString(),actual,msg);
    }

    private static int compareVersions(String s,String t){
        var a=s.split("\\.");var b=t.split("\\.");
        for(int i=0;i<Math.max(a.length,b.length);i++){
            BigInteger x=i<a.length?new BigInteger(a[i]):BigInteger.ZERO;
            BigInteger y=i<b.length?new BigInteger(b[i]):BigInteger.ZERO;
            if(!x.equals(y))return x.compareTo(y);
        }
        return 0;
    }
    private static int evaluate(String expression){
        int sum=0;
        for(String term:expression.replace(" ","").replace("-","+-").split("\\+")){
            String[] a=term.split("(?=[*/])");
            int value=Integer.parseInt(a[0]);
            for(int i=1;i<a.length;i++){
                int k=Integer.parseInt(a[i].substring(1));
                value=a[i].startsWith("*")?value*k:value/k;
            }
            sum+=value;
        }
        return sum;
    }
    private static List<String> addresses(String s){
        var ans=new ArrayList<String>();
        for(int a=1;a<s.length();a++)
            for(int b=a+1;b<s.length();b++)
                for(int c=b+1;c<s.length();c++){
                    List<String> parts=List.of(s.substring(0,a),s.substring(a,b),s.substring(b,c),s.substring(c));
                    if(parts.stream().allMatch(p->p.length()<=3&&Integer.parseInt(p)<=255&&
                            Integer.toString(Integer.parseInt(p)).equals(p)))ans.add(String.join(".",parts));
                }
        return ans;
    }
    private static int longestBlock(List<Integer> a,List<Integer> b){
        int best=0;
        int[][] dp=new int[a.size()+1][b.size()+1];
        for(int i=0;i<a.size();i++)for(int j=0;j<b.size();j++)
            if(a.get(i).equals(b.get(j)))best=Math.max(best,dp[i+1][j+1]=1+dp[i][j]);
        return best;
    }
    private static int square(String[] grid){
        int best=0;
        for(int i=0;i<grid.length;i++)for(int j=0;j<grid[i].length();j++){
            for(int n=1;i+n<=grid.length&&j+n<=grid[i].length();n++){
                boolean full=true;
                for(int r=i;r<i+n;r++)if(grid[r].substring(j,j+n).contains("0"))full=false;
                if(full)best=Math.max(best,n*n);
            }
        }
        return best;
    }
    private static int area(String text){
        var grid=Arrays.stream(text.split(";")).map(CodeTopTest::numbers).toList();
        int rows=grid.size(),cols=grid.getFirst().size(),ans=0;
        boolean[][] visited=new boolean[rows][cols];
        for(int i=0;i<rows;i++)for(int j=0;j<cols;j++){
            if(visited[i][j]||grid.get(i).get(j)==0)continue;
            int size=0;
            var todo=new ArrayDeque<Integer>();todo.add(i*cols+j);
            while(!todo.isEmpty()){
                int pos=todo.remove(),x=pos/cols,y=pos%cols;
                if(visited[x][y]||grid.get(x).get(y)==0)continue;
                visited[x][y]=true;size++;
                if(x>0)todo.add(pos-cols);
                if(x+1<rows)todo.add(pos+cols);
                if(y>0)todo.add(pos-1);
                if(y+1<cols)todo.add(pos+1);
            }
            ans=Math.max(ans,size);
        }
        return ans;
    }
    private static List<Object> queue(String[] commands){
        var q=new ArrayDeque<Integer>();var out=new ArrayList<>();
        for(int i=0;i<commands.length;i++){
            switch(commands[i]){
                case "push" -> q.add(Integer.parseInt(commands[++i]));
                case "pop" -> out.add(q.remove());
                case "peek" -> out.add(q.element());
                case "empty" -> out.add(q.isEmpty());
                default -> throw new AssertionError(commands[i]);
            }
        }
        return out;
    }
    private static int byStages(List<Integer> rolls){
        var r=rolls.iterator();
        while(true){
            int n=(r.next()-1)*7+r.next();
            if(n<=40)return 1+(n-1)%10;
            n=(n-41)*7+r.next();
            if(n<=60)return 1+(n-1)%10;
            n=(n-61)*7+r.next();
            if(n<=20)return 1+(n-1)%10;
        }
    }

    @Test void everyFourRollPrefixHasAnUnbiasedOutcomeOrOneRestart()throws Exception {
        int[] count=new int[10];
        var rand=Catalog.get("rand10").algorithm();
        for(int a=1;a<=7;a++)for(int b=1;b<=7;b++)for(int c=1;c<=7;c++)for(int d=1;d<=7;d++){
            String input=a+" "+b+" "+c+" "+d;
            if(input.equals("7 7 7 7")){
                assertThrows(IllegalArgumentException.class,()->rand.run(input));
                assertEquals("10",rand.run(input+" 6 5").result());
            }else count[Integer.parseInt(rand.run(input).result())-1]++;
        }
        for(int x:count)assertEquals(240,x);
    }

    private static final class Node {
        final int v;
        Node left,right;
        Node(String s){v=Integer.parseInt(s);}
    }
    private static Node parse(String[] tokens){
        Node root=new Node(tokens[0]);
        var parents=new ArrayDeque<Node>();parents.add(root);
        int i=1;
        while(i<tokens.length){
            Node p=parents.remove();
            String l=tokens[i++],r=i<tokens.length?tokens[i++]:"null";
            if(!l.equals("null"))parents.add(p.left=new Node(l));
            if(!r.equals("null"))parents.add(p.right=new Node(r));
        }
        return root;
    }
    private static int height(Node p){
        return p==null?0:1+Math.max(height(p.left),height(p.right));
    }
    private static boolean balanced(Node p){
        return p==null||Math.abs(height(p.left)-height(p.right))<=1&&balanced(p.left)&&balanced(p.right);
    }
    private static void leaves(Node p,List<Integer> path,List<List<Integer>> result){
        if(p==null)return;
        var extended=new ArrayList<>(path);extended.add(p.v);
        if(p.left==null&&p.right==null)result.add(extended);
        leaves(p.left,extended,result);
        leaves(p.right,extended,result);
    }
    private static void visit(Node p,int depth,long column,List<Map<Long,Integer>> rows){
        if(p==null)return;
        if(rows.size()==depth)rows.add(new TreeMap<>());
        rows.get(depth).put(column,p.v);
        visit(p.left,depth+1,column*2,rows);visit(p.right,depth+1,column*2+1,rows);
    }
    private static List<String> edges(Frame f){
        return f.board().networks().getFirst().edges().stream()
                .map(e->e.from()+" "+e.label()+" "+e.to()).sorted().toList();
    }
    private static Object referenceTree(String id,String[] lines,Trace t){
        Node root=parse(words(lines[0]));
        if(id.equals("balanced-tree"))return balanced(root);
        if(id.equals("sum-root-numbers")||id.equals("path-sum-list")){
            var paths=new ArrayList<List<Integer>>();leaves(root,List.of(),paths);
            if(id.equals("path-sum-list"))
                return paths.stream().filter(p->p.stream().mapToInt(x->x).sum()==Integer.parseInt(lines[1])).toList();
            assertEquals(edges(t.at(0)),edges(t.last()),"Morris traversal must remove every temporary edge");
            return paths.stream().mapToLong(p->p.stream().mapToLong(x->x).reduce(0,(n,d)->10*n+d)).sum();
        }
        var rows=new ArrayList<Map<Long,Integer>>();visit(root,0,1,rows);
        if(id.equals("tree-width"))return rows.stream().mapToLong(row->
                Collections.max(row.keySet())-Collections.min(row.keySet())+1).max().orElse(0);
        var result=new ArrayList<List<Integer>>();
        for(var row:rows){
            var level=new ArrayList<>(row.values());
            if(result.size()%2!=0)Collections.reverse(level);
            result.add(level);
        }
        return result;
    }

    @Test void longInputAndRepeatedKeys()throws Exception {
        verify("compare-version","9".repeat(116)+".00\n1."+"2".repeat(110));
        verify("parse-int","-"+"9".repeat(199));
        verify("reverse-words","  数组  and  链表  ");
        verify("largest-number","12 121 1212 12121 121212 12121212 0 1000000000 999999999");
        verify("largest-number","0 0 0");
        verify("multiply-strings","9".repeat(200)+"\n"+"8".repeat(200));
        verify("repeated-subarray","1 1 1 0 ".repeat(16).strip()+"\n"+"1 0 1 1 ".repeat(16).strip());
        verify("maximal-square",("1".repeat(16)+" ").repeat(16).strip());
        verify("max-island",String.join(";",Collections.nCopies(16,"1 ".repeat(16).strip())));
    }
}
