package cn.algostudio.library;

import cn.algostudio.core.*;
import java.io.*;
import java.nio.charset.StandardCharsets;
import java.nio.file.*;
import java.util.*;
import java.util.zip.*;

/** Create the coverage ledger and runnable handouts from the same listings as the application. */
public final class CourseRelease {
    private CourseRelease(){}
    private static final List<String> TOPICS=List.of("基础算法","数组与双指针","滑动窗口","链表","栈队列与堆","二叉树",
        "递归与回溯","贪心","动态规划","图论","进阶数据结构","技巧","字符串","哈希表","数学");
    private static final String BASE="algo-library/src/main/resources/";
    private record Row(Lesson lesson,Problem link,int steps,int pictures,int quizzes,int javaLines,int cppLines,int pythonLines,int random,int boundary){}
    private static void require(boolean ok,String error){
        if(!ok)throw new IllegalStateException(error);
    }
    private static Row audit(Lesson j,String[] test)throws Exception{
        String id=j.id();Lesson c=CppCatalog.get(id),py=PythonCatalog.get(id);
        var u=CppCatalog.unit(id);int n=j.examples().size();
        require(test!=null&&test.length>=10&&"PASS".equals(test[9]),"缺少跨语言对照结果 "+id);
        require(Integer.parseInt(test[3])==n&&Integer.parseInt(test[8])==n&&n>=3,"样例已更改，需重新验证 "+id);
        int random=Integer.parseInt(test[2]),edge=0;for(int i=4;i<=7;i++)edge+=Integer.parseInt(test[i]);
        require(random>0,"缺少随机验证 "+id);
        require(j.scenario().length()>=12&&j.scenario().equals(c.scenario()),"题意缺失 "+id);
        require(!j.time().isBlank()&&!j.space().isBlank()&&!j.boundary().isBlank()&&!j.format().isBlank(),"资料缺失 "+id);
        require(!j.template().isBlank()&&!c.template().isBlank()&&!py.template().isBlank(),"缺少模板 "+id);
        int steps=0,boards=0,qs=0;
        Set<Integer> jl=new HashSet<>(),cl=new HashSet<>(),pl=new HashSet<>();
        for(var ex:j.examples()){
            Trace t=j.algorithm().run(ex.input());
            require(t.at(0).op()==Op.START&&t.last().op()==Op.OUTPUT&&t.result().equals(ex.expected()),"首尾或结果异常 "+id);
            for(int i=0;i<t.size();i++){
                Frame f=t.at(i);int line=u.locate(f.line());steps++;
                require(f.number()==i+1&&!f.explanation().isBlank()&&j.notes().containsKey(f.line())&&c.notes().containsKey(line),
                        "缺少步骤或注释 "+id+" L"+f.line());
                int python=PythonCatalog.locate(id,f.line());
                require(py.notes().containsKey(python),"缺少 Python 注释 "+id+" L"+python);
                jl.add(f.line());cl.add(line);pl.add(python);
                if(!Board.EMPTY.equals(f.board()))boards++;
                if(i>0&&f.quiz()!=null){
                    qs++;require(f.quiz().accepts(f.quiz().answer()),"预测题答案不匹配 "+id);
                }
            }
        }
        require(boards>0&&qs>0,"缺少画面或预测 "+id);
        return new Row(j,Problem.of(j),steps,boards,qs,jl.size(),cl.size(),pl.size(),random,edge);
    }
    private static void put(ZipOutputStream zip,String path,String data)throws IOException{
        var entry=new ZipEntry("AlgoStudio-Exercises/"+path);entry.setTime(0);
        zip.putNextEntry(entry);zip.write((data+(data.endsWith("\n")?"":"\n")).getBytes(StandardCharsets.UTF_8));zip.closeEntry();
    }
    private static void handout(ZipOutputStream zip,Row r)throws IOException{
        Lesson j=r.lesson,c=CppCatalog.get(j.id());String folder=j.id()+"/";
        put(zip,folder+"java/acm/Main.java",j.acm());
        put(zip,folder+"java/solution/Solution.java",j.solution());
        put(zip,folder+"java/template/Solution.java","import java.util.*;\nimport java.io.*;\n\nclass Solution {\n"+j.template().indent(4)+"}");
        put(zip,folder+"cpp/acm/main.cpp",c.acm());
        put(zip,folder+"cpp/solution/Solution.cpp",c.solution());
        put(zip,folder+"cpp/template/Solution.cpp","#include <bits/stdc++.h>\nusing namespace std;\n\n"+c.template());
        Lesson py=PythonCatalog.get(j.id());
        put(zip,folder+"python/acm/main.py",py.acm());
        put(zip,folder+"python/solution/Solution.py",py.solution());
        put(zip,folder+"python/template/Solution.py",py.template());
        StringBuilder note=new StringBuilder("# "+j.name()+"\n\n["+r.link.label()+"]("+r.link.url()+")");
        var q=Question.of(j.id());
        var count=CodeTopFrequency.of(j.id());
        if(r.link.related())note.append(" 是关联练习，接口或任务可能有差异。");
        Tutorial.of(j.id()).ifPresent(t->note.append("\n\n[").append(t.caption()).append(" · ")
                .append(t.title()).append("](").append(t.url()).append(")。文章的解法和本课演示可能不同。"));
        note.append("\n\n**").append(count.heading()).append("** · ").append(q.difficulty())
            .append(" · ").append(CodeTop.DATE).append(" 频度快照\n\n").append(count.detail())
            .append("\n\n## 题目 · ").append(q.title()).append("\n\n").append(q.body())
            .append("\n\n### 输入与输出\n\n").append(j.format())
            .append("\n\n### 数据范围与约定\n\n").append(q.constraints())
            .append("\n\n### 示例 1\n\n输入\n\n~~~text\n").append(Question.show(j.examples().getFirst().input()))
            .append("\n~~~\n\n输出\n\n~~~text\n").append(Question.show(j.examples().getFirst().expected()))
            .append("\n~~~\n\n").append(q.exampleNote()).append("\n\n[全部样例](#手算样例)");
        CodeTop.forProblem(j.id()).ifPresent(item->{
            note.append("\n\n## 选择解法\n\n").append(item.category()).append(" · ").append(item.rationale()).append("\n\n");
            for(var choice:item.methods()){
                boolean self=choice.id().equals(j.id());
                note.append("- ").append(item.preferred(choice.id())?"**最优解** · ":"")
                    .append("[").append(choice.name()).append("](../").append(choice.id()).append("/README.md)")
                    .append(self?" · 当前课例":"").append('\n');
            }
        });
        q.companionSql().ifPresent(sql->note.append("\n\n## SQL 对照\n\n")
                .append(q.sqlNotice().orElse("这道数据库题在三种语言中用数组和记录演示。下面的查询可单独用于原题的表结构。"))
                .append("\n\n~~~sql\n")
                .append(sql).append("\n~~~\n"));
        if(j.id().startsWith("rand10"))note.append("\n\n判题时使用题目提供的 rand7()，移除本地回放输入和同名辅助方法。");
        note.append("\n\n## 练习目标\n\n").append(j.scenario())
            .append("\n\n## 先备知识\n\n").append(j.prerequisite()).append("\n\n## 解题思路\n\n")
            .append(j.principle()).append("\n\n").append(j.proof()).append("\n\n## 变量与不变量\n\n")
            .append(j.variables()).append("\n\n").append(j.invariant()).append("\n\n## 复杂度\n\n")
            .append(j.time()).append("\n\n").append(j.space()).append("\n\n## 边界与误区\n\n")
            .append(j.boundary()).append("\n\n").append(j.mistakes()).append("\n\n## 面试表达\n\n").append(j.pitch());
        implementationNotes(note,j,c,"C++20");
        implementationNotes(note,j,py,"Python 3.14");
        note.append("\n\n## 手算样例\n");
        note.append("\n\n[Java 21](java/acm/Main.java) · [C++20](cpp/acm/main.cpp) · [Python 3.14](python/acm/main.py)\n\n")
            .append("三种语言读取同一份输入。\n");
        int k=0;
        for(Example ex:j.examples()){
            String tag=String.format(Locale.ROOT,"%02d",++k);
            put(zip,folder+"cases/"+tag+".in",ex.input().isEmpty()?"\"\"":ex.input());
            put(zip,folder+"cases/"+tag+".out",ex.expected());
            note.append("\n").append(k).append(". [输入](cases/").append(tag).append(".in) · [预期输出](cases/").append(tag).append(".out)\n");
        }
        put(zip,folder+"README.md",note.toString());
    }
    /** Keep differences visible in the standalone handout, including language-specific complexity. */
    private static void implementationNotes(StringBuilder note,Lesson base,Lesson other,String language) {
        String[] labels={"输入输出","准备知识","解题思路","正确性","变量","不变量","时间","空间","边界","易错点","面试表达"};
        List<String> defaults=guidance(base),specific=guidance(other);
        boolean heading=false;
        for(int i=0;i<labels.length;i++){
            if(specific.get(i).equals(defaults.get(i)))continue;
            if(!heading)note.append("\n\n## ").append(language).append(" 实现说明\n");
            heading=true;
            note.append("\n- **").append(labels[i]).append("**　").append(specific.get(i).replace("\n"," "));
        }
    }
    private static List<String> guidance(Lesson lesson){
        return List.of(lesson.format(),lesson.prerequisite(),lesson.principle(),lesson.proof(),lesson.variables(),
            lesson.invariant(),lesson.time(),lesson.space(),lesson.boundary(),lesson.mistakes(),lesson.pitch());
    }

    private static String report(List<Row> rows){
        int samples=0,frames=0,questions=0,random=0;
        for(Row r:rows){
            samples+=r.lesson.examples().size();frames+=r.steps;questions+=r.quizzes;random+=r.random;
        }
        var s=new StringBuilder("# 算法覆盖清单\n\n");
        s.append("[CodeTop 频度与多解法](#codetop) · [力扣热题 100](#leetcode-热题-100)\n\n");
        s.append("本次构建有 **").append(rows.size()).append(" 个独立课例**，共 ").append(samples)
            .append(" 组内置样例，").append(frames).append(" 个语义步骤，").append(questions)
            .append(" 次可触发的预测，另有 ").append(random).append(" 组跨语言随机输入。多专题引用和三种编程语言均不重复计数。\n\n");
        s.append("""
                ## 核对方式

                - 运行列的三项依次为 Java 21、C++20 和 Python 3.14。✓ 表示内置样例全部相符，程序及短模板的独立构建验证见[测试报告](TEST_REPORT.md)。有限样例无法证明所有输入都正确。
                - 动画列记录非空画布帧数 / 总帧数。逐项检查步骤解释、复杂度和边界说明。输入列表示提供可编辑的输入格式，随机列是实际通过的非固定输入数。
                - 同步列记录样例触达的不重复 Java / C++ / Python 行数。每个事件都有解释、源码行和中文注释。同一行可以触发多次事件。预测列记录所有样例中的可答题次数。
                - 样例列是内置用例数，额外边界列统计补充的边界、Unicode、空值及应拒绝的输入。自动化结果源于原生交叉测试，详见 [C++ 对照](docs/reports/cpp-parity.tsv)和 [Python 对照](docs/reports/python-parity.tsv)。
                - 点击题号访问力扣。标有“练习”的是延伸题，可能只共享一个知识点。题单归属见下方独立核对表。源码链接指向带埋点的 Java 课件和带行号映射的 C++、Python 课件，干净源码可从练习包或应用中导出。

                ## 按专题查找

                """);
        var done=new HashSet<String>();
        for(int ix=0;ix<TOPICS.size();ix++){
            String group=TOPICS.get(ix);
            var groupRows=rows.stream().filter(r->Arrays.asList(r.lesson.topics().split(",")).contains(group)).toList();
            s.append("### ").append(ix<11?Character.toString('A'+ix)+" · ":"").append(group).append("（").append(groupRows.size()).append("）\n\n");
            s.append("| 课例 | CodeTop | 力扣 | Java / C++ / Python | 动画帧 | 输入 | 解释 | 复杂度 | 边界说明 | 样例 | 额外边界 | 同步行 | 预测 | 随机 | 自动化 | 源码 |\n")
             .append("|---|---|---|---|---:|---|---|---|---|---:|---:|---:|---:|---:|---|---|\n");
            for(Row r:groupRows){
                Lesson l=r.lesson;String key=l.id();done.add(key);
                s.append("| ").append(l.name().replace("|","\\|")).append(" | ").append(CodeTopFrequency.of(key).badge())
                    .append(" | [").append(r.link.label()).append("](").append(r.link.url())
                    .append(") | ✓ / ✓ / ✓ | ").append(r.pictures).append('/').append(r.steps)
                    .append(" | ✓ | ✓ | ✓ | ✓ | ").append(l.examples().size()).append(" | ").append(r.boundary)
                    .append(" | ").append(r.javaLines).append('/').append(r.cppLines).append('/').append(r.pythonLines).append(" | ").append(r.quizzes)
                    .append(" | ").append(r.random).append(" | 通过 | [J](").append(BASE).append("lessons/").append(key)
                    .append(".algo) / [C++](").append(BASE).append("cpp/").append(key).append(".cpp) / [Py](").append(BASE).append("python/").append(key).append(".py) |\n");
            }
            s.append('\n');
        }
        require(done.size()==rows.size(),"有课例未列入专题");
        s.append("## LeetCode 热题 100\n\n[力扣官方学习计划](https://leetcode.cn/studyplan/top-100-liked/)核对日期为 2026-12-26。题号和链接短名逐项匹配。按题单顺序列出每道题的首选课程，其他课程对同一题的引用不增加计数。\n\n");
        s.append("| 序 | 题单分组 | 官方题目 | 应用内课例 | 编号 |\n|---:|---|---|---|---|\n");
        int order=0;
        for(Catalog.Hot h:Catalog.hot()){
            var lesson=Catalog.byNumber(h.number()).orElseThrow();
            var l=CodeTop.forProblem(lesson.id()).map(CodeTop.Entry::lesson).orElse(lesson);
            require(l.slug().equals(h.slug()),"题号不对应 "+h.number());
            s.append("| ").append(++order).append(" | ").append(h.group()).append(" | [").append(h.number()).append(" · ").append(h.name())
             .append("](").append(l.link()).append(") | ").append(l.name()).append(" | ").append(l.id()).append(" |\n");
        }
        require(order==100,"官方题单数量有误");
        for(var item:CodeTop.all())for(var solver:item.methods())
            require(done.contains(solver.id()),"题单未核验 "+solver.id());
        return s.append(topTable(false)).toString();
    }

    private static String topTable(boolean local) {
        int total=CodeTop.all().stream().mapToInt(e->e.methods().size()).sum();
        var s=new StringBuilder("## CodeTop\n\n[CodeTop](https://codetop.cc/) 默认总榜前 "+CodeTop.LIMIT+" 名，")
            .append(CodeTop.DATE).append(" 离线快照，合计 ").append(total).append(" 种解法，每种都包含 Java、C++ 和 Python。")
            .append("出现次数采用网站的频度，同一题切换解法不会重复累计。排名、频度和难度之后可能变化。\n\n")
            .append("按题目约束在收录的解法中优先比较时间和辅助空间，同阶时推荐一种。")
            .append("补充题链接到相关力扣练习。剑指 Offer 使用对应的 LCR 编号。原新增标记保留前 100 题中当时补齐的 26 题。\n\n")
            .append("[前 100](#前-100) · [第 101 至 300 名](#第-101-至-300-名) · [第 301 至 500 名](#第-301-至-500-名) · [第 501 名起](#第-501-名起)\n\n");
        for(var item:CodeTop.all()){
            String section=switch(item.rank()){
                case 1 -> "前 100";
                case 101 -> "第 101 至 300 名";
                case 301 -> "第 301 至 500 名";
                case 501 -> "第 501 名起";
                default -> "";
            };
            if(!section.isEmpty())s.append("\n### ").append(section).append("\n\n")
                .append("| 名次 | 出现次数 | 榜单题目与练习链接 | 难度 | 最优解分类 | 解法与源码 | 原新增 |\n")
                .append("|---:|---:|---|---|---|---|:---:|\n");
            var link=Problem.of(item.lesson());
            s.append("| ").append(item.rank()).append(" | ").append(item.frequency()).append(" 次 | ")
                .append(item.key()).append(" · ").append(item.title()).append(" [")
                .append(item.key().startsWith("补充题") ? "练习 "+link.code() : link.label()).append("](")
                .append(link.url()).append(") | ").append(item.level()).append(" | ")
                .append(item.category()).append(" | ");
            for(var choice:item.methods()){
                if(item.preferred(choice.id()))s.append("**最优解** · ");
                else s.append("<br>");
                String id=choice.id();
                if(local)s.append("[").append(choice.name()).append("](").append(id).append("/README.md)");
                else s.append(choice.name()).append(" [Java](").append(BASE).append("lessons/").append(id)
                      .append(".algo) · [C++](").append(BASE).append("cpp/").append(id).append(".cpp) · [Python](")
                      .append(BASE).append("python/").append(id).append(".py)");
            }
            s.append(" | ").append(item.added()?"✓":"").append(" |\n");
        }
        return s.append('\n').toString();
    }
    public static void main(String[] args)throws Exception{
        Path dir=Path.of(args[0]),parity=Path.of(args[1]);Files.createDirectories(dir);
        Path python=Path.of(args[2]);
        require(Files.readAllLines(parity).equals(Files.readAllLines(python)),"Python 与 C++ 的通过项不一致，请重跑完整验证。");
        Map<String,String[]> tested=new HashMap<>();
        for(String line:Files.readAllLines(parity)){
            String[] cells=line.split("\t",-1);tested.put(cells[0],cells);
        }
        var rows=new ArrayList<Row>();
        var idx=new StringBuilder("""
                # AlgoStudio · 离线练习包

                一次只运行一个课例下的一份程序。源文件为 UTF-8。Java 使用 JDK 21，C++ 使用带 bits/stdc++.h 的 GCC 和 C++20，Python 使用 3.14 标准库。也可以在 AlgoStudio 代码实验室打开 acm 文件，把 cases 下 .in 文件的内容粘贴到标准输入，运行后和同名 .out 比较。

                在一个课例目录中用 Windows 命令提示符运行第一个示例。

                ~~~bat
                javac -encoding UTF-8 java\\acm\\Main.java
                java -cp java\\acm Main < cases\\01.in
                g++ -std=c++20 cpp\\acm\\main.cpp -o demo.exe
                demo.exe < cases\\01.in
                python -I -B -X utf8 python\\acm\\main.py < cases\\01.in
                ~~~

                solution 是完整题解类，template 是相同输入约定下的默写模板，两者均无 main 入口。树和链表的辅助结构供本地测试，在线提交前应按平台给出的类型和接口调整。关联练习的差异在课例说明中标出。

                [按 CodeTop 排名、出现次数与最优解查找](#codetop)

                ## 课程索引

                """);
        try(var zip=new ZipOutputStream(new BufferedOutputStream(Files.newOutputStream(dir.resolve("AlgoStudio-Exercises.zip"))),StandardCharsets.UTF_8)){
            for(var l:Catalog.all()){
                Row r=audit(l,tested.get(l.id()));rows.add(r);handout(zip,r);
                idx.append("- [").append(l.name()).append("](").append(l.id()).append("/README.md) · ")
                        .append(CodeTopFrequency.of(l.id()).badge()).append(" · ").append(l.topics()).append('\n');
            }
            idx.append('\n').append(topTable(true));
            put(zip,"README.md",idx.toString());
        }
        Files.writeString(dir.resolve("ALGORITHM_COVERAGE.md"),report(rows));
        System.out.println("Verified course pack: "+rows.size()+" courses");
    }
}
