package cn.algostudio.library;

import cn.algostudio.core.Lesson;
import java.util.*;

/** Ranks and frequencies belong to problems. Each solver has its own source, examples and trace. */
public final class CodeTop {
    public static final String DATE = "2026-12-29";
    public static final int FIRST = 100;
    public static final int MIDDLE = 300;
    public static final int TOP_500 = 500;
    public static final int LIMIT = Catalog.expected("ranks");
    public record Method(String id, String name) {
        public Lesson lesson() { return Catalog.get(id); }
    }
    public record Entry(int rank, String key, int difficulty, int frequency, String originalId, String lessonId,
                        String title, String category, boolean added, String rationale, String sourceTitle, List<Method> methods) implements LessonGroup {
        public Lesson lesson() { return Catalog.get(lessonId); }
        public String method() { return methods.getFirst().name(); }
        public String nameOf(String id) {
            return methods.stream().filter(x -> x.id().equals(id)).findFirst().orElseThrow().name();
        }
        public String level() { return switch (difficulty) {
            case 1 -> "简单"; case 2 -> "中等"; case 3 -> "困难";
            default -> throw new IllegalStateException("题单难度越界");
        }; }
        public boolean preferred(String id) { return lessonId.equals(id); }
        public String badge() { return "CT " + rank + " · " + frequency + " 次"; }
        public String heading() { return "CodeTop 第 " + rank + " 名 · " + frequency + " 次"; }
        private static String compact(String text) {
            return text.replace(" ", "").replace("　", "").toLowerCase(Locale.ROOT);
        }
        public boolean matchesTitle(String text) {
            String query = compact(text);
            return query.equals(compact(title)) || query.equals(compact(sourceTitle));
        }
        public String description(String id) {
            return heading() + " · " + level() + " · " + DATE + " 快照\n"
                    + (compact(title).equals(compact(sourceTitle)) ? "" : "榜单题名 · " + sourceTitle + "\n")
                    + category + " · 最优解 · " + method() + (preferred(id) ? "" : "\n当前解法 · " + nameOf(id));
        }
        public String keywords() {
            return "CodeTop " + rank + " " + key + " " + key.replace(" ", "") + " " + title + " " + sourceTitle + " " + category + " "
                    + frequency + "次 " + methods.stream().map(m->m.name()+" "+m.id()).reduce("",(a,b)->a+" "+b)
                    + (originalId.equals("kth-from-end") ? " 剑指Offer22 Offer22 LCR 140 LCR140 训练计划 II" : "");
        }
    }
    private record Index(List<Entry> entries, Map<String,Entry> bySolver) {}
    private static final Index INDEX = load();
    public static List<Entry> all() { return INDEX.entries(); }
    public static List<Entry> top100() { return all().subList(0, FIRST); }
    public static List<Entry> top300() { return all().subList(0, MIDDLE); }
    public static List<Entry> top500() { return all().subList(0, TOP_500); }
    /** Rank is 1-based and always refers to the full snapshot, regardless of a sidebar filter. */
    public static Optional<Entry> atRank(int rank) {
        return rank < 1 || rank > all().size() ? Optional.empty() : Optional.of(all().get(rank-1));
    }
    /** A unique representative when counting or ordering problems. */
    public static Optional<Entry> forLesson(String id) { return forProblem(id).filter(e -> e.preferred(id)); }
    /** Includes all implementations, but never a related exercise that just shares a URL. */
    public static Optional<Entry> forProblem(String id) { return Optional.ofNullable(INDEX.bySolver().get(id)); }
    private CodeTop() {}

    private static Index load() {
        var methods = new LinkedHashMap<Integer,List<Method>>();
        for(String line : Catalog.read("solutions.tsv").lines().toList()){
            if(line.isBlank())continue;
            String[] row = line.split("\\t",-1);
            if(row.length!=3 || row[1].isBlank() || row[2].isBlank())throw new IllegalStateException("解法表无效");
            methods.computeIfAbsent(Integer.parseInt(row[0]), k -> new ArrayList<>()).add(new Method(row[1],row[2]));
        }
        var all = new ArrayList<Entry>();
        var bySolver = new LinkedHashMap<String,Entry>();
        var keys = new HashSet<String>();
        int last = Integer.MAX_VALUE;
        for(String line : Catalog.rankedFiles().stream().flatMap(name->Catalog.read(name).lines()).toList()){
            if(line.isBlank())continue;
            String[] f = line.split("\\t",-1);
            if(f.length!=11 || !f[8].matches("[01]"))throw new IllegalStateException("CodeTop 课程资料不完整");
            int rank = Integer.parseInt(f[0]);
            var e = new Entry(rank,f[1],Integer.parseInt(f[2]),Integer.parseInt(f[3]),f[4],f[5],f[6],f[7],f[8].equals("1"),f[9],f[10],
                    List.copyOf(methods.getOrDefault(rank,List.of())));
            var target = Problem.of(e.lesson());
            boolean correct = switch(e.key()){
                case "补充题4" -> e.originalId().equals("quick") && target.number()==912;
                case "补充题5" -> e.originalId().equals("merge") && target.number()==912;
                case "补充题6" -> e.originalId().equals("heap-sort") && target.number()==912;
                default -> Problem.matches(e.key(),target);
            };
            if(rank!=all.size()+1 || !keys.add(e.key()) || !correct || e.difficulty()<1 || e.difficulty()>3
                    || e.frequency()<=0 || e.frequency()>last || e.title().isBlank() || e.sourceTitle().isBlank() || e.category().isBlank()
                    || e.rationale().isBlank() || e.methods().size()<2 || !e.preferred(e.methods().getFirst().id())
                    || e.methods().stream().noneMatch(m -> m.id().equals(e.originalId())))
                throw new IllegalStateException("CodeTop 排名或课程不一致 "+e.key());
            last=e.frequency();
            for(Method m : e.methods()){
                if(bySolver.putIfAbsent(m.id(), e)!=null || !Problem.of(m.lesson()).url().equals(target.url()))
                    throw new IllegalStateException("解法不属于本题 "+m.id());
            }
            all.add(e);
        }
        if(all.size()!=LIMIT || methods.size()!=LIMIT || bySolver.size()!=Catalog.expected("methods"))throw new IllegalStateException("CodeTop 题单数量有误");
        return new Index(List.copyOf(all),Map.copyOf(bySolver));
    }
}
