package cn.algostudio.library;

import cn.algostudio.core.*;
import java.util.*;
import java.util.concurrent.ConcurrentHashMap;
import java.util.regex.*;
import java.util.stream.Collectors;

/**
 * The two lessons have the same semantic operations, but separate executable source
 * and line tables. The C++ result is checked before a trace can reach the UI.
 * VM-level instruction stepping lives in algo-debugger (JDI or GDB/MI).
 */
public final class CppCatalog {
    private CppCatalog(){}
    private static final String HEAD="#include <bits/stdc++.h>\nusing namespace std;\n\n";
    private static final Pattern MARK=Pattern.compile("^@(\\d+(?:,\\d+)*)(?:\\s+(.*))?$");
    private static final String IO=Catalog.read("cpp/io.hpp");
    private static final Map<String,Unit> UNITS=new ConcurrentHashMap<>();
    private static final Map<String,Lesson> LESSONS=new ConcurrentHashMap<>();
    public static boolean contains(String id){
        return CppCatalog.class.getResource("/cpp/"+id+".cpp")!=null;
    }
    public static Lesson get(String id){
        return LESSONS.computeIfAbsent(id,key->{
            var base=Catalog.get(key);var unit=unit(key);
            var guide=new Guide(base);
            return new Lesson(key,base.name(),base.topics(),base.difficulty(),base.leetcode(),base.slug(),
                base.scenario(),guide.format(),guide.prerequisite(),guide.principle(),guide.proof(),guide.variables(),
                guide.invariant(),guide.time(),guide.space(),guide.boundary(),guide.mistakes(),guide.pitch(),
                unit.template(),base.examples(),HEAD+unit.body(),unit.acm(),unit.notes(),input->{
                    Trace semantic=base.algorithm().run(input);
                    String result=NativeCourse.run(key,input);
                    if(!result.equals(semantic.result()))throw new IllegalStateException("C++ 与教学模型的输出不同，已停止回放。请保留这组输入并检查课例 "+key+"。");
                    return map(semantic,unit,result);
                });
        });
    }
    private static Trace map(Trace semantic,Unit u,String result){
        List<Frame> frames=new ArrayList<>(semantic.size());
        int[] javaLines=new int[semantic.size()];
        var calls=new IdentityHashMap<Call,Call>();
        for(int i=0;i<semantic.size();i++){
            Frame f=semantic.at(i);
            javaLines[i]=f.line();
            List<Call> stack=f.stack().stream().map(c->calls.computeIfAbsent(c,u::call)).toList();
            Quiz quiz=f.quiz()==null?null:new Quiz(caption(u.id(),f.quiz().question()),f.quiz().answer(),caption(u.id(),f.quiz().reason()));
            String explanation=f.op()==Op.OUTPUT?f.explanation():caption(u.id(),f.explanation());
            frames.add(new Frame(f.number(),u.locate(f.line()),f.op(),explanation,f.board(),f.vars(),stack,
                    f.returned()==null?null:u.call(f.returned()),quiz,f.stats()));
        }
        return new Projection(List.copyOf(frames),result,javaLines);
    }
    /** Source preview only. A C++ statement may implement more than one Java statement,
     * so we retain the precise original line per step instead of reversing a many-to-one map. */
    public record SourcePosition(int javaLine,int cppLine,int pythonLine) {
        public int line(Language language){
            return switch(language){
                case JAVA -> javaLine;
                case CPP -> cppLine;
                case PYTHON -> pythonLine;
            };
        }
    }
    public static SourcePosition sourcePosition(String id,Trace trace,int step){
        int line=trace instanceof Projection p ? p.javaLines[step] : PythonCatalog.javaLine(trace,step);
        return new SourcePosition(line,unit(id).locate(line),PythonCatalog.locate(id,line));
    }
    private record Projection(List<Frame> steps,String result,int[] javaLines) implements Trace {
        public int size(){return steps.size();}
        public Frame at(int i){return steps.get(i);}
    }
    static record Unit(String id,String body,String adapter,String template,String acm,Map<Integer,String> notes,Map<Integer,Integer> lines) {
        int locate(int n){
            Integer out=lines.get(n);
            if(out==null)throw new IllegalArgumentException(id+" 缺少 C++ 行号映射 L"+n);
            return out;
        }
        Call call(Call c){return new Call(c.name(),c.args(),c.locals(),locate(c.line()),c.result());}
    }
    static Unit unit(String id){return UNITS.computeIfAbsent(id,CppCatalog::parse);}
    private static Unit parse(String id){
        Lesson base=Catalog.get(id);
        String[] blocks=Catalog.read("cpp/"+id+".cpp").split("\n%%\n",-1);
        if(blocks.length<2)throw new IllegalStateException("C++ 输入适配缺失 "+id);
        Map<Integer,String> notes=new LinkedHashMap<>(); Map<Integer,Integer> map=new TreeMap<>();
        notes.put(1,"bits/stdc++.h 是本课 GCC 工具链提供的汇总头文件，其他编译器可能需要分别引入各标准头文件。");
        notes.put(2,"引入标准库中的类型和算法名称。");
        map.put(1,1);map.put(2,2);
        int n=3;
        StringBuilder body=new StringBuilder();
        for(String raw:blocks[0].lines().toList()){
            n++;int p=raw.indexOf("//");
            String line=(p<0?raw:raw.substring(0,p)).stripTrailing();
            String note=p<0?"":raw.substring(p+2).strip();
            var matcher=MARK.matcher(note);
            if(matcher.matches()){
                var anchors=matcher.group(1).split(",");
                for(String ref:anchors)map.put(Integer.valueOf(ref),n);
                if(matcher.group(2)!=null)note=matcher.group(2);
                else note=Arrays.stream(anchors).map(Integer::parseInt).map(base.notes()::get).filter(Objects::nonNull)
                        .distinct().collect(Collectors.joining("。"));
            }
            if(line.strip().startsWith("class Solution")||line.strip().startsWith("struct Solution")){
                map.putIfAbsent(4,n);
                if(note.isBlank())note="Solution 封装本题所需的方法和数据。每次运行使用独立实例。";
            }
            if(note.isBlank())note=switch(line.strip()){
                case "public:" -> "公开接口，可在输入输出程序中创建对象后调用。";
                case "private:" -> "辅助方法和内部状态仅在类内使用。";
                case "protected:" -> "只允许本类和派生类访问。";
                default -> "";
            };
            if(!note.isBlank())notes.put(n,note);
            body.append(line).append('\n');
        }
        String implementation=body.toString().stripTrailing();
        String adapter=blocks[1].strip();
        String compact=blocks.length>2?blocks[2].strip():shortForm(implementation);
        String acm=HEAD+implementation+"\n\n"+ioFor(adapter)+"\n\nauto solve(In& in, Solution& s) {\n"+
            adapter.indent(4)+"}\n\n"+"""
            int main() {
                ios::sync_with_stdio(false);
                cin.tie(nullptr);
                try {
                    In in(cin);
                    Solution solution;
                    cout << render(solve(in, solution)) << '\\n';
                } catch (const exception& e) {
                    cerr << e.what() << '\\n';
                    return 1;
                }
            }
            """;
        return new Unit(id,implementation,adapter,compact,acm,Map.copyOf(notes),Map.copyOf(map));
    }
    // Keep the same interface and helper types. Only fold self-contained one-statement blocks.
    // The native parity suite compiles the result separately and runs the same official samples.
    private static String shortForm(String body){
        var lines=body.lines().toList();
        var dense=new ArrayList<String>();
        for(int i=0;i<lines.size();i++){
            String line=lines.get(i),s=line.strip();
            if(s.isEmpty())continue;
            if(i+2<lines.size()&&s.endsWith(") {")&&(s.startsWith("if (")||s.startsWith("for (")||s.startsWith("while ("))){
                String next=lines.get(i+1).strip();
                if(lines.get(i+2).strip().equals("}")&&line.length()+next.length()<=98
                    &&next.endsWith(";")&&next.indexOf(';')==next.length()-1&&!next.contains("{")&&!next.contains("}")
                    &&!next.matches("(?:if|for|while|do|switch)\\b.*")){
                    dense.add(line.substring(0,line.length()-1)+next);i+=2;continue;
                }
            }
            dense.add(line);
        }
        return String.join("\n",dense);
    }
    private static String ioFor(String run){
        StringBuilder out=new StringBuilder();boolean keep=true;
        for(String line:IO.lines().toList()){
            if(line.startsWith("// @")){
                keep=switch(line.substring(4)){
                    case "all" -> true;
                    case "text" -> run.contains(".text")||run.contains("toUnits")||run.contains("asUtf8")||run.contains("u16string");
                    case "grid" -> run.contains(".grid(");
                    case "chars" -> run.contains(".chars(");
                    case "commands" -> run.contains(".initial(")||run.contains(".operations(");
                    default -> throw new IllegalStateException("未知 C++ 输入组件 "+line);
                };
            }else if(keep)out.append(line).append('\n');
        }
        return out.toString().stripTrailing();
    }
    /**
     * Only static course copy goes through the type-name conversion. Lesson examples,
     * serialized null markers, quiz answers and user-supplied strings have their own syntax.
     */
    private static final Pattern LONG=Pattern.compile("(?<![A-Za-z0-9_])(?<!long )long(?! long)(?![A-Za-z0-9_])");
    private static String numericTypes(String text){
        if(text.contains("long"))text=LONG.matcher(text).replaceAll("long long");
        return text.replace("Integer.MAX_VALUE","INT_MAX").replace("Integer.MIN_VALUE","INT_MIN")
                .replace("Long.MIN_VALUE","LLONG_MIN");
    }

    // Data in the shared trace retains its language-neutral identity. Explain how to read
    // those labels in the actual C++ listing, including the difference between . and ->.
    private record Guide(Lesson base){
        String format(){
            String text=numericTypes(base.format());
            return switch(TeachingSource.of(base.id())){
                case "anagrams","min-cover","kmp","partition","unique","anagrams-variable","match-naive","partition-intervals" -> text
                        .replace("按 Java char ","按 UTF-16 编码单元").replace("Java char","UTF-16 编码单元");
                case "cycle-entry" -> text.replace("入口引用","入口节点指针");
                case "flatten" -> text.replace("沿 right 引用","沿 right 指针");
                case "merge-arrays" -> "两行分别输入非递减数组 a 和 b，空数组填 []。ACM 入口先记下两段的长度 m、n，将 a 扩到 m+n 项，再从末尾向前填入合并结果。";
                case "single-number","single-number-set" -> "一行非空整数。恰好一个数出现一次，其他每个数都出现两次。输出只出现一次的数。图中按本工具链的 32 位 int 从高位到低位展示，负数按补码显示。";
                default -> text;
            };
        }
        String prerequisite(){
            return switch(TeachingSource.of(base.id())){
                case "combine" -> "递归调用栈、vector 的 push_back 与 pop_back、引用传参与值拷贝。";
                case "cycle" -> "比较节点地址与比较节点值的区别、短路判断、快慢指针。";
                case "cycle-entry" -> "Floyd 判环、节点指针相等的含义、模运算。";
                case "decode-string" -> "十进制逐位解析、用 vector 模拟栈、u16string 的移动和追加。先手推 2[x3[a]]，看看何时取回外层前缀。";
                case "fixed-window" -> "连续子数组、求和、C++ 整数除法与浮点除法。";
                case "flatten" -> "前序遍历、子树重接、指针指向与节点身份。";
                case "invert" -> "二叉树孩子指针、队列、用临时变量交换。";
                case "list-editor","double-editor","ring-editor" -> "节点地址、指针、哨兵、下标与遍历。通过节点对象访问成员用点号，通过节点指针访问成员用 ->。";
                case "parentheses" -> "前缀计数、括号匹配、用 string 的 push_back 和 pop_back 追加与撤销字符。";
                case "permute" -> "数组原地交换、后缀区间、vector 值拷贝、回溯。";
                case "random-copy" -> "节点指针、深拷贝、用 unordered_map 建立指针之间的映射。";
                case "range-search" -> "左闭右开的二分查找、下界和上界。注意分界点和真正的元素下标不同。";
                case "remove-nth" -> "虚拟头、双指针间距、改变前驱的后继指针。";
                case "reverse" -> "C++ 指针、nullptr、单链表 next。变量表中 @ 后的数字代表节点身份，画面中的 null 表示空指针。";
                case "rob" -> "数组下标、分类讨论、std::max。用同一输入比较普通递归、记忆化搜索、自底向上填表与滚动变量四个版本。";
                case "squares" -> "零钱兑换的最后一枚思路、平方数列表、用 std::min 保留最小值。";
                case "swap-pairs" -> "指针赋值、虚拟头、链表局部重连。";
                case "unique" -> "字符串下标、unordered_map 的 contains 与按键取值、左闭右开区间。";
                case "word-break" -> "字符串前缀、布尔状态、用 s.compare(j, w.size(), w) 检查下标 j 处是否匹配，返回 0 表示相等。";
                default -> numericTypes(base.prerequisite());
            };
        }
        String principle(){
            String text=base.principle();
            return switch(TeachingSource.of(base.id())){
                case "flatten" -> text.replace("p.right","p->right");
                case "invert" -> text.replace("一对引用","一对孩子指针");
                case "reverse" -> "prev 指向反转段的头，cur 指向待处理段的头。先用 next 保存 cur->next，再让 cur->next 指向 prev。最后依次更新 prev 和 cur。";
                case "reverse-k" -> text.replace("修改引用","改写指针");
                case "search-matrix" -> text.replace("做一次 lowerBound","找出第一个不小于目标的位置");
                case "sort-list" -> text.replace("next 引用","next 指针");
                default -> text;
            };
        }
        String proof(){
            String text=base.proof();
            return switch(TeachingSource.of(base.id())){
                case "double-editor" -> text.replace("邻近的引用","相邻节点的指针");
                case "list-editor" -> text.replace("目标的引用","目标的后继指针");
                case "random-copy" -> "第一遍把旧链中每个节点的地址映射到一个新节点的地址，并让 nullptr 映射到自身。第二遍将每条边的目标地址翻译成副本地址，所以环、前向边和空边都保留，副本不会指回原链。";
                case "remove-nth" -> text.replace("slow.next","slow->next");
                default -> text;
            };
        }
        String variables(){
            String text=numericTypes(base.variables());
            return switch(TeachingSource.of(base.id())){
                case "words-top-buckets" -> text+" 提前结束时用 std::move 把 ans 的内容交给返回值，让调试器区分两处返回。普通代码直接写 return ans 也可以。";
                case "avl","build-tree","red-black","sorted-bst" -> text+" 变量区的左右孩子对应 p->left 与 p->right。";
                case "bfs","dfs","courses" -> text+" 变量区列出的后继序列对应 C++ 邻接表 g[u]，按建图时的插入顺序遍历。";
                case "bst" -> "p 指向当前子树的根，key 是目标键，next 指向中序后继。递归返回的新根指针要写回父节点的 p->left 或 p->right。";
                case "compression" -> text.replace("真实引用方向","从节点指向父节点的方向");
                case "dijkstra","merge-k-lists" -> text.replace("PriorityQueue","priority_queue");
                case "double-editor" -> text+" dummy 与 tail 是哨兵对象，dummy.next 与 tail.prev 用点号访问。left、right 是指针，写作 left->next、right->prev。";
                case "flatten" -> text+" p->left 和 p->right 是当前节点的孩子指针，pred->right 用于接回旧右子树。";
                case "group-anagrams" -> "freq 是 26 项字母频数。key 用逗号隔开各计数。groups 把每个键映射到 ans 的组下标，groups.size() 就是当前组数。";
                case "invert" -> "root 保存原根，q 保存待交换节点，p 指向当前节点。tmp 保留原来的 p->left，才能在写入新左孩子后把原左子树接到 p->right。";
                case "kth-largest-heap" -> "k 是堆容量，high 是小根堆，x 是当前输入。堆满后 high.top() 是已读前缀的第 k 大值。图中展示同一批候选值的合法小根堆序。";
                case "lca","symmetric" -> text.replace("空引用","空指针");
                case "list-editor","ring-editor" -> text+" dummy 是哨兵对象，访问 dummy.next 时用点号。left 是指针，写作 left->next。";
                case "longest-sequence" -> "seen 用于去重和查找，order 只记录每个数第一次出现的顺序。x 是候选起点，end 是第一个尚未纳入的值，best 记录最大长度。用 long long 给端点加减留出空间。";
                case "lru" -> "index 用 unique_ptr 管理节点，prev 和 next 只负责连接。哨兵是对象，head.next 指向最新项，tail.prev 指向最旧项。oldest 是指针，以 oldest->key 取淘汰键。";
                case "random-copy" -> "copies 以旧节点指针为键、副本指针为值。p 遍历原链，q 指向对应副本。通过映射设置 q->next 和 q->random，空指针仍映射到 nullptr。";
                case "remove-nth" -> text+" slow->next 指向待删项。";
                case "stream-median" -> text.replace("PriorityQueue","priority_queue")+" 两堆的元素数量分别由 low.size() 和 high.size() 取得。";
                case "two-sum" -> "first 保存每个数第一次出现的下标。用 long long 计算差值 need。j 是 first.find(need) 返回的迭代器。变量区用空标记表示 j == first.end()，命中时显示下标 j->second。";
                case "word-break" -> "i 是要验证的前缀长度，j = i − int(w.size()) 是候选切点。先排除 j < 0，再检查 dp[j] 和末段匹配。prev[i] 记录成功切点供复原。";
                default -> text;
            };
        }
        String invariant(){
            String text=base.invariant();
            return switch(TeachingSource.of(base.id())){
                case "hash-editor" -> "每个键只出现一次，所在桶与散列值相符。沿链查找时 prev 指向前驱，prev->next.get() == p。连接改变前，p 只借用节点地址，所有权留在链中。";
                case "intersection" -> text.replace("两个引用","两个指针");
                case "list-editor" -> text.replace("到 null","到 nullptr");
                case "merge-lists" -> text.replace("tail.next","tail->next");
                case "random-copy" -> text.replace("两条引用","两个指针");
                case "reverse-k","swap-pairs" -> text.replace("before.next","before->next");
                default -> text;
            };
        }
        String time(){
            String text=base.time();
            return switch(TeachingSource.of(base.id())){
                case "fixed-window" -> "O(n)。每个数恰好加入一次，至多移走一次。每轮循环只做常数次加减和比较。";
                case "group-anagrams" -> "期望 O(L + 26n)。扫描并复制 n 个词共处理 L 个字母。每个词编码 26 项频数，单项位数受输入限制，unordered_map 的插入和查找按平均代价计算。";
                case "heap-ops" -> "设最多有 h 项。读堆顶和 build 标记都是 O(1)。上浮或下沉最多 O(log(h+1)) 层，vector 末尾追加均摊 O(1)。逐项插入 n 项最多 O(n log(n+1))，drain 取走 r 项最多 O(r log(r+1))，均已计入整批追加开销。";
                case "invert" -> text.replace("两条引用","两个孩子指针");
                case "kruskal" -> "通常为 O(V + E log(E+1))。初始化并查集要 O(V)，按大小合并使查根路径至多为对数级。stable_sort 在临时缓冲充足时需要 O(E log(E+1)) 次比较，否则比较上界放宽到 O(E log²(E+1))。";
                case "lca" -> text.replace("返回引用","返回的指针");
                case "level" -> text.replace("两条孩子引用","两个孩子指针");
                case "merge-intervals","non-overlap" -> "排序后扫描一次，耗时 O(n)。C++20 的 stable_sort 在临时缓冲充足时用 O(n log n) 次比较，缓冲不足时比较次数的上界为 O(n log² n)。";
                case "merge-lists" -> text.replace("一次引用","一个后继指针");
                case "min-stack" -> "top、getMin 和 pop 仅访问 vector 尾部，均为 O(1)。push 向两个 vector 各追加一次，偶尔扩容，均摊 O(1)。共 m 次命令耗时 O(m)。";
                case "phone" -> "若各位字母数量的乘积为 M，输入长度为 n，叶子处复制字符串共 O(n · M)。每层分支最多 4 个，最坏为 O(n · 4ⁿ)。";
                case "single-number" -> "O(n)。本工具链使用 32 位 int，每个输入只做一次固定字长的异或。二进制逐位拆分由画面完成。";
                case "word-break" -> "最坏 O(n · D · L + n)。每个前缀最多试 D 个词，每次 compare 比较至多 L 个字符。复原时各段总长度为 n。";
                default -> text;
            };
        }
        String space(){
            String text=numericTypes(base.space());
            return switch(TeachingSource.of(base.id())){
                case "avl","bst","red-black" -> text.replace("常数个引用","常数个指针")
                        .replace("若用节点池统一释放，本批累计分配 k 个节点时，池另需 O(k) 空间。",
                                "本课的 deque 节点池在删除时保留已断开节点，累计构造 k 个节点需 O(k) 存储。");
                case "bubble","selection","insertion","heap-sort","quick","merge" ->
                        text+"以上按排序过程的辅助空间计算。函数通过引用修改 a，按值返回的 vector 副本另占 O(n)。";
                case "cookies" -> "双指针扫描只需 O(1)。本课的 std::sort 在原数组上排序，常见实现使用对数深度的调用栈。两次排序依次进行，峰值为 O(log(max(n,m)+1))。";
                case "cycle","cycle-entry","flatten","merge-lists","palindrome-list","path-sum","remove-nth",
                        "reverse","reverse-k","sort-list","swap-pairs","symmetric","valid-bst" -> text.replace("引用","指针");
                case "double-editor","list-editor","ring-editor" -> "单次改链只需 O(1) 个临时指针。deque 节点池保留本批构造的全部 k 个节点，包括已断开的节点，占 O(k)。输出当前 n 项另需 O(n)。";
                case "group-anagrams" -> "包括输出共 O(L + 26n)。groups 只存频数键及组下标，ans 按值保存所有单词。当前词的计数数组只有 26 项。";
                case "heap-ops" -> "堆的 vector 占 O(h)。迭代上浮和下沉只需 O(1) 个临时变量。若读出 q 个值，返回的 out 占 O(q)。";
                case "longest-sequence" -> "O(n)。seen 保存不同值以便查找，order 另存这些值的首次出现顺序。两者都不超过 n 项。";
                case "lru" -> "O(capacity)。哈希表以 unique_ptr 管理各缓存节点，链表用前后指针连接相同节点。新增时最多暂时超出容量一项，两个哨兵占常数空间。";
                case "median-two" -> "O(1)。span 只描述原数组的一段连续区间，交换两个只读视图无需复制元素。其余只保存切分位置和相邻值。";
                case "merge-intervals" -> "O(n)。答案最多包含 n 段，stable_sort 还可能申请 O(n) 临时缓冲。";
                case "merge-k-lists" -> text.replace("一个引用","一个节点指针");
                case "min-cover" -> "O(min(m, Σ))。只为目标串中的不同字符建表。s.substr(start, best) 按长度复制答案，另计 O(best) 输出空间。";
                case "non-overlap" -> "扫描只用 O(1) 个变量。stable_sort 可能使用 O(n) 临时缓冲，另有递归调用栈。";
                case "random-copy" -> "O(n)。copies 记录 n 对节点指针以及空指针映射。输出另需 n 个新节点，地址由本课的 deque 节点池保持有效。";
                case "triangle" -> "结果占 O(n²)。当前行最多 O(n) 项，写完用 move 把存储交给 ans。计入正在构造的那一行，峰值临时空间为 O(n)。";
                case "trie" -> "已有 P 个不同非空前缀时，根和各前缀共 P+1 个节点。每个节点有 26 个 unique_ptr，固定字母表下共 O(P+1) 空间。迭代查询额外 O(1)。";
                default -> text;
            };
        }
        String boundary(){
            String text=numericTypes(base.boundary());
            return switch(TeachingSource.of(base.id())){
                case "ct958-ordered","ct958-prefix" -> "演示矩阵行列各为 1 至 6，每格取值为负一百至一百，K 在负十万到十万之间。若没有符合条件的非空矩形，函数返回 nullopt，ACM 程序输出 null。";
                case "decode-string" -> text+" ACM 入口按 UTF-16 编码单元判断字母。单独调用默认版本时，iswalpha 的分类还受当前区域设置影响。";
                case "inorder","preorder","postorder" -> text.replace("按引用区分节点","按地址区分节点");
                case "merge-intervals" -> "空集合返回 []。端点相等也有交集，完全包含时右界不变。比较器直接用 a[0] < b[0]，避免两个极端整数相减溢出。";
                case "merge-k-lists" -> "k 为 0 或所有链皆空时直接得到 []。值相等的节点都要保留。比较器直接使用 a->val > b->val，避免两个 int 极值相减溢出。";
                case "palindrome-list" -> text.replace("原始引用顺序","原始连接顺序");
                case "path-count" -> text.replace("防止 int 累加回绕","避免有符号 int 累加溢出");
                case "reverse" -> "空链表直接返回 nullptr。单节点的 next 仍为 nullptr。反转后，原头节点必须成为尾节点。";
                case "top-frequency" -> text.replace("HashMap","unordered_map");
                default -> text;
            };
        }
        String mistakes(){
            String text=numericTypes(base.mistakes());
            return switch(TeachingSource.of(base.id())){
                case "bfs" -> "出队时才标记会让多个父节点把同一顶点重复入队。queue 用 push 入队，先用 front 读取队首，再用 pop 移除。pop 没有返回值。";
                case "bst" -> text.replace("保留旧引用","保留旧指针");
                case "combine" -> "用 ans.push_back(path) 复制当前组合。若改用 move(path)，调用者就不能假设路径内容仍在，回溯时也无法按原计划 pop_back。";
                case "cycle" -> text.replace("fast.next","fast->next");
                case "decode-string" -> "读到数字后要乘 10 再加新位。前缀通过 move(cur) 交给栈顶，移出后的字符串仍有效，但内容未指定。调用 cur.clear() 让下一层从空串开始。";
                case "flatten" -> text.replace("p.left","p->left").replace("p.right","p->right");
                case "group-anagrams" -> "不同频数的十进制表示直接拼接可能相同，键中要保留分隔符。unordered_map 存组下标，避免 ans 扩容后继续使用旧元素的地址。";
                case "hash-editor" -> "同桶不等于同键，碰撞时还要沿链比较。删除时先把 prev->next 的所有权移到 victim，再将 victim->next 移给前驱，保住整条后缀。末尾的排序只用于展示结果。";
                case "inorder" -> "ans.push_back(node->val) 应放在左、右子树的递归调用之间。先判断 node == nullptr，避免解引用空指针。";
                case "invert" -> "连续写 p->left = p->right 和 p->right = p->left 会丢失原左子树。先用 tmp 保存它。要交换的是孩子指针，单换值无法交换整棵子树。";
                case "lcs" -> "字符不等时直接清零会变成最长公共连续子串。i 与 j 是前缀长度，因此应比较 a[i-1] 和 b[j-1]。";
                case "level" -> "先固定本层的 size，避免循环条件随 q.size() 变化。将 level 移入 ans 后，它仍有效但内容未指定，下一轮要从空行开始。";
                case "palindrome-cut" -> "s.substr(start, end - start + 1) 的第二个参数是长度，不能把 end + 1 当作长度。遇到非回文片段仍要继续，例如 ab 不对称，aba 却可以选中。";
                case "permute" -> "交换后要换回，避免污染兄弟分支。ans.push_back(a) 按值保存当前排列，后续交换不会改变已收集的副本。";
                case "phone" -> "数字字符要先减去 '0' 才能用作下标。ans.push_back(path) 把当前字符串复制到结果中，回溯后改写 path[i] 不会改变旧答案。";
                case "postorder" -> "ans.push_back(node->val) 应放在两次子树递归都返回之后。先判断 node == nullptr，避免解引用空指针。";
                case "preorder" -> "ans.push_back(node->val) 应放在两次子树递归之前。先判断 node == nullptr，避免解引用空指针。";
                case "random-copy" -> "节点值可能重复，必须用地址区分节点。q->random 需要指向 copies.at(p->random)，直接复制原指针会让新链指回旧链。";
                case "reverse" -> "先把 cur->next 存进 next，再改变箭头方向。循环结束时 cur == nullptr，新头是 prev。更新 prev 时仍需保留当前节点地址。";
                case "single-number" -> text.replace("Java 的 ^","C++ 的 ^");
                case "sort-list" -> text.replace("tail.next","tail->next");
                case "subarray-k" -> text.replace("使用 Set 只记录是否出现过","用 unordered_set 只记录是否出现过");
                case "swap-pairs" -> text.replace("b.next","b->next");
                case "symmetric" -> text.replace("a.left 与 b.left","a->left 与 b->left");
                case "triangle" -> "先处理首尾，防止 c−1 为负或 c 超出上一行。把 row 移入 ans 后，不要假设它还保留原内容。下一行要从空的 vector 开始。";
                case "valid-parens-length" -> text.replace("再调用 charAt(j)","再访问 s[j]");
                default -> text;
            };
        }
        String pitch(){
            return switch(TeachingSource.of(base.id())){
                case "cycle","invert" -> base.pitch().replace("引用","指针");
                case "heap-sort" -> "我把最大值放到堆顶，逐次换到未排序部分的末尾，每次只修复一条路径。最坏时间为 O(n log n)，原地调整只用常数空间。函数按值返回的结果副本另计。";
                case "random-copy" -> "我先为每个旧节点分配一个副本，再按地址映射连接副本的 next 和 random。即使边指向尚未访问的节点或形成环，目标副本也已存在。";
                default -> base.pitch();
            };
        }
    }

    /**
     * Captions can contain verbatim text from the learner. Convert only known phrases in
     * the courses that produce them. The graphic label "null" and its quiz answer remain
     * valid even when the corresponding source expression is nullptr.
     */
    static String caption(String id,String text){
        return switch(TeachingSource.of(id)){
            case "add-lists" -> text.replace("两条数字链后面的哨兵负责接收结果。","dummy 是结果链的哨兵，tail 从它的地址开始向后接入各位。");
            case "avl","bst" -> text.replace("返回替代该位置的引用","返回替代该位置的节点指针");
            case "combine" -> text.replace("若只保存 path 的引用，稍后的删除会把这个答案一起改掉。",
                    "push_back 复制了 path，稍后撤销选择不会改动已保存的组合。");
            case "cycle-entry" -> text.replace("无环，返回 null","无环，返回 nullptr");
            case "decode-string" -> switch(text){
                case "普通字母只占一个 Java char。" -> "本课中每次 push_back 追加一个 char16_t，长度增加一个 UTF-16 编码单元。";
                case "新建独立的内层缓冲，开始收集方括号中的文本。" -> "外层前缀已保存在栈中。清空 cur，从空串开始收集括号内的文本。";
                default -> text;
            };
            case "depth" -> text.replace("depth(null)","depth(nullptr)");
            case "double-editor","list-editor","ring-editor" -> text
                    .replace("node.next","node->next").replace("node.prev","node->prev")
                    .replace("left.next","left->next").replace("right.prev","right->prev")
                    .replace("victim.next","victim->next").replace("victim.prev","victim->prev")
                    .replace("cur.next","cur->next").replace("cur.prev","cur->prev");
            case "intersection" -> text.replace("两个引用指向同一对象","两个指针指向同一节点");
            case "invert" -> text.replace("返回原来的根对象","返回原来的根指针");
            case "kth-largest-heap" -> text.replace("教学堆序不依赖 JDK 内部布局。",
                    "图中展示候选值的一种合法堆序，priority_queue 不公开底层数组的排列。");
            case "lru" -> text.replace("当前摘下的对象仍由局部引用持有。",
                    "节点仍由 index 中的 unique_ptr 管理，局部指针 p 可以继续使用。");
            case "max-path" -> text.replace("置为 long 最小值","置为 LLONG_MIN");
            case "merge-k-lists","merge-lists" -> text.replace("tail.next","tail->next");
            case "palindrome-list" -> text.replace("允许引用不同","节点地址可以不同");
            case "random-copy" -> text.replace("空引用","空指针");
            case "remove-nth" -> text.replace("slow.next","slow->next");
            case "reverse" -> text.replace("prev = null，","prev = nullptr，").replace("cur.next","cur->next")
                    .replace("cur 已经为 null，","cur 已经为 nullptr，").replace("空引用填 null","空指针按图中标记填 null");
            case "swap-pairs" -> text.replace("a.next","a->next").replace("暂时保留两个引用","暂时保留两个节点指针");
            case "valid-bst" -> text.replace("用更宽的 long 上下界","用更宽的 long long 上下界");
            default -> text;
        };
    }
}
