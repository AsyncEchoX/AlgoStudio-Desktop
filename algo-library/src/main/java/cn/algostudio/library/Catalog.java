package cn.algostudio.library;

import cn.algostudio.core.*;
import java.io.*;
import java.nio.charset.StandardCharsets;
import java.util.*;
import java.util.function.Function;
import java.util.stream.Collectors;

/** Only metadata is parsed at runtime. All lesson methods were compiled by javac during the build. */
public final class Catalog {
    private Catalog() {}
    public record Hot(int number,String slug,String name,String group,String difficulty) {}
    private static final Properties COUNTS=new Properties();
    static {
        try { COUNTS.load(new StringReader(read("catalog.properties"))); }
        catch(IOException e){throw new UncheckedIOException(e);}
    }
    public static int expected(String name) {
        return Integer.parseInt(Objects.requireNonNull(COUNTS.getProperty(name),name));
    }
    static List<String> rankedFiles() { return List.of(COUNTS.getProperty("parts").split(",")); }
    private static final Set<String> SQL=Set.of(COUNTS.getProperty("sql").split(","));
    static boolean hasSql(String id) { return SQL.contains(id); }
    private static final String IN=read("In.java.txt");
    private static final List<Hot> HOT=read("hot100.tsv").lines().filter(s->!s.isBlank()).map(s->{
        String[] p=s.split("\t");
        return new Hot(Integer.parseInt(p[0]),p[1],p[2],p[3],p[4]);
    }).toList();
    public static final List<String> STARS=List.of("binary","quick","reverse","unique","jump","jump2",
        "partition","preorder","combine","rob","daily","dijkstra");
    private static final Map<String,Lesson> ALL=init();
    public static List<Hot> hot(){ return HOT; }
    public static Lesson get(String id){
        Lesson l=ALL.get(id);
        if(l==null) throw new IllegalArgumentException("未找到课程 "+id);
        return l;
    }
    public static Lesson get(String id, Language language){
        return switch(language){
            case JAVA -> get(id);
            case CPP -> CppCatalog.get(id);
            case PYTHON -> PythonCatalog.get(id);
        };
    }
    public static Collection<Lesson> all(){return ALL.values();}
    /** A numeric LC ID must not resolve to an LCR or interview problem with the same digits. */
    public static Optional<Lesson> byNumber(int n) {
        String number = Integer.toString(n);
        return all().stream().filter(l -> l.leetcode()==n && Problem.of(l).code().equals(number))
                .filter(l -> CodeTop.forProblem(l.id()).map(e -> e.originalId().equals(l.id()) || STARS.contains(l.id())).orElse(true))
                .min(Comparator.comparingInt(l -> CodeTop.forProblem(l.id())
                        .map(e -> e.key().matches("[0-9]+") ? (STARS.contains(l.id()) ? 0 : 1) : 1000)
                        .orElseGet(() -> STARS.contains(l.id()) ? 2 : Set.of("range-search","window-max",
                                "kth-largest","courses","trie","valid-bst","lower").contains(l.id()) ? 3 : 10+l.id().length())));
    }
    static String read(String file) {
        try (InputStream stream=Catalog.class.getResourceAsStream("/"+file)) {
            return new String(Objects.requireNonNull(stream,file).readAllBytes(),StandardCharsets.UTF_8)
                .replace("\r\n","\n");
        } catch(IOException e) {throw new UncheckedIOException(e);}
    }
    private static Map<String,Lesson> init(){
        Map<String,Algorithm> index=new LinkedHashMap<>();
        Index.load(index);
        Map<String,Lesson> map=new LinkedHashMap<>();
        for (var entry:index.entrySet()) {
            String id=entry.getKey();
            try { map.put(id,parse(id,entry.getValue())); }
            catch(Exception e) {throw new IllegalStateException("课程元数据不完整 "+id,e);}
        }
        if(map.size()!=expected("lessons"))throw new IllegalStateException("课程数量与清单不符");
        return Collections.unmodifiableMap(map);
    }
    /** In a one-line template, \n starts a new source line. \\n denotes the Java escape itself. */
    static String decodeTemplate(String encoded) {
        var source=new StringBuilder(encoded.length());
        for(int i=0;i<encoded.length();) {
            if(encoded.startsWith("\\\\n",i)) {
                source.append("\\n");
                i+=3;
            } else if(encoded.startsWith("\\n",i)) {
                source.append('\n');
                i+=2;
            } else {
                source.append(encoded.charAt(i++));
            }
        }
        return source.toString();
    }
    private static Lesson parse(String id, Algorithm algorithm) {
        String[] halves=read("lessons/"+id+".algo").split("\n%%\n",2);
        Map<String,String> meta=new HashMap<>();
        List<Example> examples=new ArrayList<>();
        for(String line:halves[0].split("\n")) {
            if(line.isBlank()||line.startsWith("#"))continue;
            int split=line.indexOf('=');
            String key=line.substring(0,split),value=line.substring(split+1).strip();
            if(key.equals("case")) {
                int pos=value.indexOf("=>");
                String expected=value.substring(pos+2).strip();
                examples.add(new Example(value.substring(0,pos).strip().replace('|','\n'),expected.equals("\"\"")?"":expected));
            } else meta.put(key,switch(key) {
                case "run" -> value;
                case "template" -> decodeTemplate(value);
                default -> value.replace("\\n","\n");
            });
        }
        Function<String,String> f=k->Objects.requireNonNull(meta.get(k),k);
        StringBuilder code=new StringBuilder("import java.util.*;\nimport java.io.*;\n\nclass Solution {\n");
        int n=4;
        Map<Integer,String> notes=new LinkedHashMap<>();
        notes.put(1,"导入集合、数组与工具类。");
        notes.put(2,"ACM 入口使用缓冲字符流。");
        notes.put(4,"Solution 封装解法。每次测试新建实例，避免上次调用遗留状态。");
        for(String line:halves[1].lines().toList()) {
            if(line.stripLeading().startsWith("//>")||line.stripLeading().startsWith("//<"))continue;
            n++;
            int comment=line.indexOf("//");
            if(comment>=0) {
                String note=line.substring(comment+2).strip();
                if(!note.isBlank())notes.put(n,note);
                line=line.substring(0,comment).stripTrailing();
            }
            code.append(line).append('\n');
        }
        String solution=code.append('}').toString();
        // Two node-only interfaces need a root pointer for the animation. The standalone
        // driver builds the same nodes, without registering a root in the teaching view.
        String driver=f.apply("run").replaceAll("s\\.__view\\.node\\(\"[^\"]+\",\\s*\\w+\\);\\s*", "");
        if(driver.contains("__view"))throw new IllegalStateException("演示标记进入导出程序 "+id);
        String acm=solution+"\n\n"+"""
            public class Main {
                static Object solve(In in, Solution s) throws Exception {
                    %s
                }
                public static void main(String[] args) throws Exception {
                    BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
                    PrintWriter out = new PrintWriter(System.out);
                    In in = new In(br);
                    Object value = solve(in, new Solution());
                    String text = Arrays.deepToString(new Object[]{value});
                    out.println(text.substring(1, text.length() - 1));
                    out.flush();
                }
            }

            """.formatted(driver)+IN;
        return new Lesson(id,f.apply("name"),f.apply("topics"),Integer.parseInt(f.apply("difficulty")),
            Integer.parseInt(f.apply("lc")),f.apply("slug"),f.apply("scene"),f.apply("format"),f.apply("pre"),f.apply("idea"),
            f.apply("proof"),f.apply("vars"),f.apply("invariant"),f.apply("time"),f.apply("space"),
            f.apply("boundary"),f.apply("mistakes"),f.apply("pitch"),f.apply("template"),
            examples,solution,acm,notes,algorithm);
    }
}
