package cn.algostudio.library;

import cn.algostudio.core.*;
import java.util.*;
import java.util.concurrent.ConcurrentHashMap;
import java.util.regex.Pattern;
import java.util.stream.Collectors;

/** Executable Python listings share the semantic board, never the displayed source line. */
public final class PythonCatalog {
    private PythonCatalog() {}
    private static final Pattern ANCHOR = Pattern.compile("^(.*?)  # @(\\d+(?:,\\d+)*|-)(?: (.+))?$");
    private static final String IO = Catalog.read("python/io.py");
    private static final Map<String,Map<String,String>> GUIDES = loadGuides();
    private static final Map<String,Unit> UNITS = new ConcurrentHashMap<>();
    private static final Map<String,Lesson> LESSONS = new ConcurrentHashMap<>();

    public static boolean contains(String id) {
        return PythonCatalog.class.getResource("/python/" + id + ".py") != null;
    }
    /** Algorithm-specific explanations take precedence over shared terminology. */
    private static Map<String,Map<String,String>> loadGuides() {
        var known = Set.of("format","prerequisite","principle","proof","variables","invariant",
                "time","space","boundary","mistakes","pitch");
        Map<String,Map<String,String>> result = new HashMap<>();
        for (String row : Catalog.read("python/guide.tsv").lines().toList()) {
            String[] items = row.split("\t",-1);
            if (items.length != 3 || !known.contains(items[1]) || items[2].isBlank()
                    || !contains(items[0]) || items[0].equals("io")
                    || result.computeIfAbsent(items[0], k -> new HashMap<>()).putIfAbsent(items[1],items[2]) != null)
                throw new IllegalArgumentException("Python 讲解字段无效或重复 " + items[0]);
        }
        result.replaceAll((id,m) -> Map.copyOf(m));
        return Map.copyOf(result);
    }
    public static Lesson get(String id) {
        return LESSONS.computeIfAbsent(id, key -> {
            var b = Catalog.get(key);
            var u = unit(key);
            var g = GUIDES.getOrDefault(TeachingSource.of(key),Map.of());
            return new Lesson(key, b.name(), b.topics(), b.difficulty(), b.leetcode(), b.slug(),
                    b.scenario(), g.getOrDefault("format",guide(b.format())),
                    g.getOrDefault("prerequisite",guide(b.prerequisite())),
                    g.getOrDefault("principle",guide(b.principle())), g.getOrDefault("proof",guide(b.proof())),
                    variables(b,u,g.getOrDefault("variables",guide(b.variables()))),
                    g.getOrDefault("invariant",guide(b.invariant())), g.getOrDefault("time",time(b)),
                    g.getOrDefault("space",space(b)), g.getOrDefault("boundary",guide(b.boundary())),
                    g.getOrDefault("mistakes",guide(b.mistakes())), g.getOrDefault("pitch",guide(b.pitch())),
                    u.template(), b.examples(), u.body(), u.acm(), u.notes(), input -> {
                Trace model = b.algorithm().run(input);
                String output = PythonCourse.run(u.acm(), input);
                if (!model.result().equals(output))
                    throw new IllegalStateException("Python 与教学模型的结果不同，已停止回放。请保留输入并检查课例 " + key + "。");
                return project(u, model, output);
            });
        });
    }
    static Trace project(Unit u, Trace model, String result) {
        List<Frame> frames = new ArrayList<>(model.size());
        int[] javaLines = new int[model.size()];
        var calls = new IdentityHashMap<Call,Call>();
        for (int i=0; i<model.size(); i++) {
            Frame f = model.at(i);
            javaLines[i] = f.line();
            List<Call> stack = f.stack().stream().map(c -> calls.computeIfAbsent(c,u::call)).toList();
            Quiz q = f.quiz()==null ? null : new Quiz(caption(f.quiz().question()), f.quiz().answer(), caption(f.quiz().reason()));
            frames.add(new Frame(f.number(), u.locate(f.line()), f.op(),
                    f.op()==Op.OUTPUT ? f.explanation() : caption(f.explanation()), f.board(), f.vars(), stack,
                    f.returned()==null ? null : u.call(f.returned()), q, f.stats()));
        }
        return new Projection(List.copyOf(frames),result,javaLines);
    }
    private record Projection(List<Frame> steps,String result,int[] javaLines) implements Trace {
        public int size() { return steps.size(); }
        public Frame at(int i) { return steps.get(i); }
    }
    static int javaLine(Trace trace, int step) {
        return trace instanceof Projection p ? p.javaLines[step] : trace.at(step).line();
    }
    static int locate(String id, int javaLine) { return unit(id).locate(javaLine); }
    static Unit unit(String id) { return UNITS.computeIfAbsent(id, PythonCatalog::parse); }
    record Unit(String id,String body,String acm,String template,Map<Integer,String> notes,Map<Integer,Integer> lines) {
        int locate(int line) {
            Integer at = lines.get(line);
            if (at==null) throw new IllegalArgumentException(id + " 缺少 Python 行号映射 L" + line);
            return at;
        }
        Call call(Call c) { return new Call(c.name(), c.args(), c.locals(), locate(c.line()), c.result()); }
    }
    private static Unit parse(String id) {
        var base = Catalog.get(id);
        String[] blocks = Catalog.read("python/" + id + ".py").split("\n# %%\n",-1);
        if (blocks.length!=2) throw new IllegalArgumentException("Python 输入适配缺失 " + id);
        List<String> code = new ArrayList<>();
        Map<Integer,Integer> lines = new TreeMap<>();
        Map<Integer,String> notes = new TreeMap<>();
        for (String raw : blocks[0].lines().toList()) {
            var m = ANCHOR.matcher(raw);
            if (raw.isBlank()) { code.add(""); continue; }
            if (!m.matches()) throw new IllegalArgumentException(id + " 缺少 Python 逐行说明 " + (code.size()+1));
            code.add(m.group(1));
            String note = m.group(3);
            if (!m.group(2).equals("-")) {
                List<Integer> refs = Arrays.stream(m.group(2).split(",")).map(Integer::valueOf).toList();
                for (int ref : refs) {
                    if (lines.put(ref,code.size())!=null)
                        throw new IllegalArgumentException(id + " 重复的 Python 行号映射 L" + ref);
                }
                if (note==null) note = refs.stream().map(base.notes()::get).filter(Objects::nonNull)
                        .map(PythonCatalog::guide).distinct().collect(Collectors.joining("。"));
            }
            if (note==null || note.isBlank()) throw new IllegalArgumentException(id + " 缺少 Python 说明 L" + code.size());
            notes.put(code.size(),note);
        }
        String body = String.join("\n",code).stripTrailing();
        String adapter = blocks[1].strip();
        String acm = body + "\n\n\n" + adapter + "\n\n\n" + ioFor(adapter) + "\n";
        String compact = body.lines().filter(line -> !line.isBlank()).collect(Collectors.joining("\n"));
        return new Unit(id,body,acm,compact,Map.copyOf(notes),Map.copyOf(lines));
    }
    private static String ioFor(String adapter) {
        StringBuilder out = new StringBuilder();
        boolean keep = true;
        for (String line : IO.lines().toList()) {
            if (line.startsWith("# @")) {
                String tag = line.substring(3);
                keep = tag.equals("all") || Arrays.stream(tag.split(",")).anyMatch(name -> adapter.contains("." + name + "("));
            } else if (keep) out.append(line).append('\n');
        }
        return out.toString().stripTrailing();
    }
    // Static copy may mention implementation details of the Java lesson. Do not rewrite
    // a learner's strings, serialized null tokens, printed results or accepted quiz answers.
    private static String caption(String text) {
        if (text.endsWith("教学堆序不依赖 JDK 内部布局。"))
            return text.replace("教学堆序不依赖 JDK 内部布局。","画布按堆的性质排列，内部存储顺序可以不同。");
        return switch(text) {
            case "普通字母只占一个 Java char。" -> "本课允许的普通字母占一个编码单元。";
            case "路径至少包含一个节点。先把全局答案置为 long 最小值。" -> "路径至少包含一个节点。初值取 −2⁶³，比合法路径和更小。";
            case "节点取值为 int，用更宽的 long 上下界覆盖全部合法键。" -> "上下界要比所有合法键更宽，才能容纳最小和最大的 32 位整数。";
            default -> text;
        };
    }
    private static String variables(Lesson b, Unit unit, String text) {
        if (TeachingSource.of(b.id()).equals("stream-median")) text += " low 在入堆时取负，读出时再还原原值。";
        if (TeachingSource.of(b.id()).equals("merge-k-lists")) text += " ticket 用来区分值相同的节点，堆无需直接比较两个节点。";
        if (TeachingSource.of(b.id()).equals("longest-sequence")) text += " 字典只使用键，按首次插入顺序检查各起点。";
        if (TeachingSource.of(b.id()).equals("n-queens")) text = text.replace("sum[r+c]","diagonal[r+c]（画布标为 sum）");
        if (unit.acm().contains("data.units()") || Set.of("unique","unique-enum","unique-set","anagrams","min-cover","cover-enum","cover-filter","partition","kmp").contains(TeachingSource.of(b.id())))
            text += " 为统一动画下标，ACM 入口把字符串按 UTF-16 编码单元展开。直接调用解法时，普通 Python 字符串按 Unicode 码位计数。";
        List<String> names = new ArrayList<>();
        String body = unit.body();
        for (String pair : List.of("sum subtotal","len span","min minimum","max maximum","from startAt",
                "pass roundNo","del removed","sorted ordered","map mapping","reversed backward","str textValue")) {
            String[] parts=pair.split(" ");
            if (body.matches("(?s).*\\b"+parts[1]+"\\b.*") &&
                    Pattern.compile("(?<![a-zA-Z0-9_.])"+parts[0]+"(?![a-zA-Z0-9_])").matcher(b.solution()).find())
                names.add(parts[0]+" → "+parts[1]);
        }
        return names.isEmpty() ? text : text+" 动画变量与 Python 源码的对应关系为 "+String.join("、",names)+"。";
    }
    private static String time(Lesson b) {
        if (TeachingSource.of(b.id()).equals("lru-time"))
            return "哈希读写平均 O(1)。为按键序重现动画，淘汰时先排序再扫描，最坏 O(C log(C+1))，C 是容量。";
        return guide(b.time());
    }
    private static String space(Lesson b) {
        return switch (TeachingSource.of(b.id())) {
            case "cookies" -> "两根指针的扫描只用 O(1) 空间。两次分别排序，临时缓冲最多 O(max(n,m))。";
            case "kth-largest-sort", "majority-sort", "sequence-sort", "permutation-sort" ->
                    "Python 排序最多使用 O(n) 辅助空间，后续下标操作只用 O(1)。";
            case "merge-arrays-sort" -> "合并后在首个列表内排序，排序缓冲最多 O(m+n)。";
            case "three-sum" -> "双指针扫描只用常数个变量，列表排序最多另需 O(n) 空间。输出至多有 O(n²) 组。";
            case "combination-sum" -> "除答案外使用 O(m+d+1) 空间，排序最多需要 O(m) 缓冲，路径和调用栈的深度不超过 d+1。";
            default -> guide(b.space());
        };
    }
    private static final Pattern INT=Pattern.compile("(?<![a-zA-Z0-9_])int(?![a-zA-Z0-9_])");
    private static final Pattern LONG=Pattern.compile("(?<![a-zA-Z0-9_])long(?![a-zA-Z0-9_])");
    private static final Pattern EXTRA_SPACE=Pattern.compile("(32 位有符号整数|Python 整数) (?=\\p{IsHan})");
    private static String guide(String text) {
        text=text.replace("Java char","UTF-16 编码单元")
                .replace("Java 整数除法与浮点除法","Python 的 // 与 /")
                .replace("Java int[] 默认用引用相等，不能直接用新建的数组作内容键。","列表可变，不能作字典的键。把 26 个计数组成元组即可按内容分组。")
                .replace("Java 的 substring 需要排他右端 start + best，C++ 的 substr 第二个参数是长度 best。","切片 s[start:start + best] 的右端不包含在结果中。")
                .replace("Java 对对象数组排序","Python 对列表排序").replace("Java 对二维数组按对象引用排序","Python 对区间列表排序")
                .replace("Java 引用、null","对象引用、None").replace("Java int 的补码","32 位补码")
                .replace("Java int 始终有 32 位","输入限制为 32 位有符号整数")
                .replace("Java 的 ^ 表示按位异或，不是乘方","Python 用 ^ 做按位异或，用 ** 做乘方")
                .replace("Java 21 将内层串重复并追加到外层","把当前字符列表重复指定次数，追加到外层前缀")
                .replace("Java 切片","Python 切片").replace("substring 的右端","切片的右端")
                .replace("PriorityQueue","heapq").replace("new String(path)","''.join(path)")
                .replace("调用 charAt(j)","访问 s[j]").replace("访问 charAt(i)","访问 a[i]")
                .replace("StringBuilder","字符列表").replace("ArrayList 的添加与按下标删除","列表的 append 与 pop")
                .replace("ArrayList","列表").replace("ArrayDeque 的 push 与 pop 在同一端操作，会改变成栈的顺序，应使用 offer 与 poll","deque 的 append 和 pop 操作同一端。广度优先遍历用 append 入队、popleft 出队")
                .replace("ArrayDeque","deque").replace("避免依赖 HashMap 的迭代顺序","这里使用字典保留键的插入顺序")
                .replace("ComparingInt 可安全比较 int 两端值","按 (节点值, 入堆序号) 排序，相等时由序号打破平局")
                .replace("使用 Set","使用 set").replace("Math.max","max").replace("Math.min","min")
                .replace("Integer.MAX_VALUE","2**31 - 1").replace("Integer.MIN_VALUE","-2**31")
                .replace("Long.MIN_VALUE","-2**63").replace("连续增加要换更大的类型","本课只演示到此")
                .replace("继续增加要换更大的类型","更大的结果也能用 Python 整数表示")
                .replace("用 long 扩展","把结果范围扩展到 64 位").replace("使用 long，要求","要求")
                .replace("乘法先提升为 long","用 Python 整数直接相乘").replace("整数加法提升到 long","用整数直接求和")
                .replace("先转 long 再加","先对两个整数求和").replace("转为 long","使用 Python 整数")
                .replace("提升到 long","使用 Python 整数").replace("合法 int 输入之和可能超过 int","两个 32 位整数相加可能需要更多位");
        String adjusted = LONG.matcher(INT.matcher(text).replaceAll("32 位有符号整数")).replaceAll("Python 整数");
        return EXTRA_SPACE.matcher(adjusted).replaceAll("$1");
    }
}
