package cn.algostudio.desktop;

import java.io.*;
import java.nio.charset.StandardCharsets;
import java.text.Normalizer;
import java.time.LocalDate;
import java.util.*;
import java.util.function.Predicate;
import java.util.regex.Pattern;

/**
 * A single sample ID identifies one public report, even if the author had multiple rounds.
 * Frequencies are derived from its unique (report, task) pairs. There is deliberately no
 * write path into the existing course catalogues or their ranking data.
 */
final class NowcoderBank {
    static final int THRESHOLD = 3;
    static final String PRACTICE = "全部实作";
    static final String ALL_MODES = "全部形式";
    static final String ALL_FAMILIES = "全部题型";
    static final String WRITTEN = "现场编程";
    private static final String THEORY = "专项问答";
    static final List<String> MODES = List.of(PRACTICE, ALL_MODES, WRITTEN, "备选编程", "口述解题",
            "读代码", "智力推理", "设计与实操", "AI 辅助", THEORY, "Java 语法", "并发问答", "SQL 问答", "语言与基础");
    static final List<String> FAMILIES = List.of(ALL_FAMILIES, "算法", "多线程", "Java 语法", "SQL", "智力题", "工程实现", "语言与工具", "系统设计", "测试与排错", "数据处理", "前端与交互");
    private static final Set<String> QUESTIONS = Set.of("SQL 问答", "并发问答", "Java 语法", "语言与基础");
    private static final Set<String> GROUPS = Set.of(PRACTICE, ALL_MODES, THEORY);
    static final String YEARS = "全部年份";
    static final Pattern PATH = Pattern.compile("/(?:discuss/[0-9]{5,21}|feed/main/detail/[0-9a-f]{32})");
    private static final Pattern SPACE = Pattern.compile("[\\p{Z}\\s·_-]+");
    private static final Pattern REPORT_ID = Pattern.compile("NC[0-9]{4}");
    private static final Pattern FINGERPRINT = Pattern.compile("[0-9a-f]{64}");
    private static final Pattern TASK_ID = Pattern.compile("[a-z0-9-]+");
    private static final Pattern TARGET = Pattern.compile("[a-zA-Z0-9_-]+");
    private static final Pattern LINES = Pattern.compile("[1-9][0-9]*(?:-[1-9][0-9]*)?");
    private static final Pattern LC_NUMBER = Pattern.compile("(?:lc)?[0-9]+");

    enum Kind {
        ALGO("算法课"), INTERVIEW("面试讲解"), NEW("新增讲解"), SEEN("题目记录");
        final String label;
        Kind(String label) { this.label = label; }
    }
    record Report(String id, LocalDate date, String company, String position, String stage,
                  String path, String note) {
        String url() { return "https://www.nowcoder.com" + path; }
        String description() { return company + " · " + position + " · " + stage; }
    }
    record Task(String id, String name, String category, Kind kind, String target, String match,
                String hint, String lessonTitle, String family) {
        boolean existing() { return kind == Kind.ALGO || kind == Kind.INTERVIEW; }
        String heading() { return lessonTitle.isBlank() ? name : lessonTitle; }
        String keywords() { return normal(String.join("|", family, name, category, match, id, lessonTitle, hint)); }
    }
    record Evidence(Report report, String lines, String mode) {
        boolean matches(String choice) {
            return ALL_MODES.equals(choice) || mode.equals(choice)
                    || PRACTICE.equals(choice) && !QUESTIONS.contains(mode)
                    || choice.equals(THEORY) && QUESTIONS.contains(mode);
        }
    }
    record Entry(Task task, List<Evidence> sources, int total, int written, String keywords) {
        int count() { return sources.size(); }
        int companyCount() {
            return (int) sources.stream().map(x -> x.report().company()).distinct().count();
        }
    }

    // Normalize the query once, regardless of the number of topics in the current scope.
    static Predicate<Entry> search(String input) {
        String needle = normal(input);
        if (needle.isBlank()) return entry -> true;
        if (!LC_NUMBER.matcher(needle).matches()) return entry -> entry.keywords().contains(needle);
        boolean exact = needle.startsWith("lc");
        String ref = "LC " + (exact ? needle.substring(2) : needle);
        String variant = ref + " ";
        return entry -> entry.task().match().equalsIgnoreCase(ref)
                || entry.task().match().startsWith(variant)
                || (!exact && entry.keywords().contains(needle) && normal(entry.task().name()).contains(needle));
    }
    record Scope(List<Report> reports, List<Entry> entries, int withTasks) {}

    private final List<Report> reports;
    private final List<Entry> entries;
    private final List<String> years;
    private final Map<String, List<String>> byReport;

    static NowcoderBank load() {
        return new NowcoderBank(read("reports"), read("tasks"), read("hits"), 3000);
    }

    // Package-private so tests can cover small fixtures without relaxing the shipped data contract.
    NowcoderBank(List<String[]> papers, List<String[]> problems, List<String[]> occurrences, int expected) {
        Map<String,Report> index = new LinkedHashMap<>();
        Map<String,Task> courses = new LinkedHashMap<>();
        Map<String,List<Evidence>> hits = new HashMap<>();
        Map<String,List<String>> names = new HashMap<>();
        Set<String> paths = new HashSet<>(), hashes = new HashSet<>(), pairs = new HashSet<>();
        for (var a : papers) {
            require(a.length == 8, "面经字段");
            var r = new Report(a[0], LocalDate.parse(a[1]), a[2], a[3], a[4], a[5], a[6]);
            require(REPORT_ID.matcher(r.id()).matches() && index.putIfAbsent(r.id(), r) == null, r.id());
            require(!r.company().isBlank() && !r.position().isBlank()
                    && !r.stage().isBlank() && r.date().getYear() >= 2024 && r.date().getYear() <= 2026, r.id());
            require(PATH.matcher(r.path()).matches() && paths.add(r.path()), r.id());
            require(FINGERPRINT.matcher(a[7]).matches() && hashes.add(a[7]), r.id());
        }
        require(index.size() == expected, "样本数");
        for (var a : problems) {
            require(a.length == 9, "题目字段");
            var task = new Task(a[0], a[1], a[2], Kind.valueOf(a[3]), a[4], a[5], a[6], a[7], a[8]);
            require(FAMILIES.contains(task.family()) && !task.family().equals(ALL_FAMILIES), task.family());
            require(TASK_ID.matcher(task.id()).matches() && !task.name().isBlank() && !task.category().isBlank()
                    && (task.kind() == Kind.SEEN ? task.target().isEmpty() : TARGET.matcher(task.target()).matches())
                    && courses.putIfAbsent(task.id(), task) == null, task.id());
        }
        for (var a : occurrences) {
            require(a.length == 4, "证据字段");
            require(MODES.contains(a[3]) && !GROUPS.contains(a[3]), a[3]);
            var r = index.get(a[0]);
            var task = courses.get(a[1]);
            require(r != null && task != null && pairs.add(a[0] + "/" + a[1]), a[0] + "/" + a[1]);
            require(LINES.matcher(a[2]).matches(), a[0]);
            String[] lines = a[2].split("-");
            require(Integer.parseInt(lines[0]) <= Integer.parseInt(lines[lines.length - 1]), a[0]);
            hits.computeIfAbsent(a[1], k -> new ArrayList<>()).add(new Evidence(r, a[2], a[3]));
        }
        var sort = Comparator.comparing(Report::date).reversed().thenComparing(Report::id);
        reports = index.values().stream().sorted(sort).toList();
        years = reports.stream().map(r -> String.valueOf(r.date().getYear())).distinct().toList();
        entries = courses.values().stream().map(task -> {
            var sources = hits.get(task.id());
            require(sources != null && !sources.isEmpty(), task.id());
            require(task.existing() || (task.kind() == Kind.NEW) == (sources.size() >= THRESHOLD), task.name());
            sources.sort(Comparator.comparing(Evidence::report, sort));
            int written = (int)sources.stream().filter(e -> WRITTEN.equals(e.mode())).count();
            return new Entry(task, List.copyOf(sources), sources.size(), written, task.keywords());
        }).sorted(order()).toList();
        // The list of problems on a report follows the same global frequency order as the main list.
        for (Entry entry : entries) for (Evidence hit : entry.sources())
            names.computeIfAbsent(hit.report().id(), k -> new ArrayList<>()).add(entry.task().name());
        names.replaceAll((id, list) -> List.copyOf(list));
        byReport = Map.copyOf(names);
    }

    static String normal(String text) {
        return SPACE.matcher(Normalizer.normalize(text, Normalizer.Form.NFKC)
                .toLowerCase(Locale.ROOT)).replaceAll("");
    }
    private static Comparator<Entry> order() {
        return Comparator.comparingInt(Entry::count).reversed()
                .thenComparing(Comparator.comparingInt(Entry::total).reversed())
                .thenComparing(e -> e.task().name())
                .thenComparing(e -> e.task().id());
    }
    private static List<String[]> read(String name) {
        try (var stream = Objects.requireNonNull(NowcoderBank.class.getResourceAsStream("/nowcoder/" + name + ".tsv"));
             var reader = new BufferedReader(new InputStreamReader(stream, StandardCharsets.UTF_8))) {
            return reader.lines().skip(1).filter(x -> !x.isBlank()).map(x -> x.split("\t", -1)).toList();
        } catch (IOException e) {
            throw new UncheckedIOException(e);
        }
    }
    private static void require(boolean condition, String id) {
        if (!condition) throw new IllegalArgumentException("牛客题单校验失败 · " + id);
    }
    int size() { return reports.size(); }
    int questionCount() { return entries.size(); }
    List<String> families() {
        var used = new HashSet<String>();
        used.add(ALL_FAMILIES);
        entries.forEach(e -> used.add(e.task().family()));
        return FAMILIES.stream().filter(used::contains).toList();
    }
    List<String> years() { return years; }
    List<String> tasksFor(Report report) { return byReport.getOrDefault(report.id(), List.of()); }
    Scope scope(String year) { return scope(year, ALL_MODES, ALL_FAMILIES); }

    Scope scope(String year, String mode, String family) {
        int y = year.equals(YEARS) ? 0 : Integer.parseInt(year);
        Predicate<Report> inside = r -> y == 0 || r.date().getYear() == y;
        var selected = reports.stream().filter(inside).toList();
        boolean all = selected.size() == reports.size() && mode.equals(ALL_MODES) && family.equals(ALL_FAMILIES);
        var questions = all ? entries : entries.stream()
                .filter(e -> family.equals(ALL_FAMILIES) || e.task().family().equals(family))
                .map(entry -> {
            var examples = entry.sources().stream().filter(x -> inside.test(x.report()) && x.matches(mode)).toList();
            return new Entry(entry.task(), examples, entry.total(), entry.written(), entry.keywords());
        }).filter(e -> e.count() > 0).sorted(order()).toList();
        int with = (int)questions.stream().flatMap(e -> e.sources().stream())
                .map(e -> e.report().id()).distinct().count();
        return new Scope(selected, questions, with);
    }
}
