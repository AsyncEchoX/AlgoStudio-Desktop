package cn.algostudio.library;

import cn.algostudio.core.Lesson;
import java.util.*;

/** The prompt is independent of the answer. Examples and formats come from the actual runnable lesson. */
public record Question(String id, String body, String constraints, String exampleNote) {
    private static final Map<String,Question> INDEX=load();

    public static Question of(String lessonId) {
        return Objects.requireNonNull(INDEX.get(lessonId),lessonId);
    }
    public String title() {
        return CodeTop.forProblem(id).map(CodeTop.Entry::title).orElseGet(()->Catalog.get(id).name());
    }
    public String difficulty() {
        return CodeTop.forProblem(id).map(CodeTop.Entry::level)
            .orElseGet(()->List.of("简单","中等","困难").get(Catalog.get(id).difficulty()-1));
    }
    public static String show(String value) { return value.isEmpty()?"\"\"":value; }
    /** Optional companion SQL, separate from the exercise prompt and the code editor. */
    public Optional<String> companionSql() {
        return Catalog.hasSql(id) ? Optional.of(Catalog.read("sql/"+id+".sql").strip()) : Optional.empty();
    }
    /** Extra instructions travel with both the viewer and the exported SQL. */
    public Optional<String> sqlNotice() {
        if(!Catalog.hasSql(id))return Optional.empty();
        return switch (Problem.of(Catalog.get(id)).slug()) {
            case "delete-duplicate-emails" -> Optional.of(
                "DELETE 会实际删除记录。请仅在一次性 SQLite 练习表中执行，切勿连接学习库或业务数据库。");
            case "nth-highest-salary" -> Optional.of(
                "这是 SQLite 参数查询。请将 :n 绑定到正整数 N，或在练习表中用所需的名次替换 :n。");
            default -> Optional.empty();
        };
    }
    public String text(Lesson lesson) {
        if(!id.equals(lesson.id()))throw new IllegalArgumentException("题目与用例不匹配");
        Problem problem=Problem.of(lesson);
        var s=new StringBuilder(title()).append(" · ").append(difficulty()).append('\n')
            .append(CodeTopFrequency.of(id).description()).append("\n")
            .append(problem.label()).append(" · ").append(problem.url());
        Tutorial.of(id).ifPresent(t->s.append('\n').append(t.caption()).append(" · ").append(t.url()));
        s.append("\n\n").append(body).append("\n\n输入与输出\n").append(lesson.format())
            .append("\n\n数据范围与约定\n").append(constraints);
        int n=0;
        for(var ex:lesson.examples()) {
            s.append("\n\n示例 ").append(++n).append("\n输入\n").append(show(ex.input()))
                .append("\n输出\n").append(show(ex.expected()));
            if(n==1)s.append("\n解释\n").append(exampleNote);
        }
        return s.toString();
    }
    private static Map<String,Question> load() {
        var questions = new HashMap<String,Question>();
        for(String line:Catalog.read("questions.tsv").lines().toList()) {
            if(line.isBlank())continue;
            String[] f=line.split("\t",-1);
            if(f.length!=4||Arrays.stream(f).anyMatch(String::isBlank))
                throw new IllegalStateException("题目表格式有误 "+f[0]);
            String id=Catalog.get(f[0]).id();
            if(questions.putIfAbsent(id,new Question(id,f[1],f[2],f[3]))!=null)
                throw new IllegalStateException("题目重复 "+id);
        }
        if(questions.size()!=Catalog.all().size())throw new IllegalStateException("存在缺少题面的课程");
        return Map.copyOf(questions);
    }
}
