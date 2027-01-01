package cn.algostudio.desktop;

import com.google.gson.Gson;
import com.google.gson.JsonElement;
import java.io.*;
import java.nio.charset.StandardCharsets;
import java.util.*;

/** Puts two independent course catalogues behind the existing two-case SQL editor. */
record SqlExercise(String id, String prompt, String code, SqlJudge.Task task,
                   Map<String,SqlJudge.Input> inputs, List<List<InterviewLesson.Grid>> sources,
                   List<InterviewLesson.Grid> expected) {
    static SqlExercise from(InterviewLesson lesson) {
        var task = SqlJudge.task(lesson.id());
        var tables = new LinkedHashMap<String,SqlJudge.Input>();
        task.tables().forEach(name -> tables.put(name, SqlJudge.input(name)));
        var last = lesson.steps().getLast();
        return new SqlExercise(lesson.id(), "", lesson.code(), task, tables, lesson.sources(),
                List.of(last.grid(0), last.grid(1)));
    }

    /** The original dataset and some extra exercises use B = A + more rows.
     * Other comparisons deliberately change existing values, e.g. stock on hand. */
    boolean appendOnly() {
        return sources.stream().allMatch(pair -> {
            var a = pair.getFirst().rows();
            var b = pair.getLast().rows();
            return b.size() >= a.size() && b.subList(0, a.size()).equals(a);
        });
    }

    private record Source(String name, List<String> columns, SqlJudge.Input input) {}
    private record Fixture(String id, String prompt, String query, List<Source> sources,
                           List<SqlJudge.Table> expected) {}
    private static final class Examples {
        static final Map<String,SqlExercise> ALL = read();
        private static Map<String,SqlExercise> read() {
            var exercises = new LinkedHashMap<String,SqlExercise>();
            try (var in = Objects.requireNonNull(SqlExercise.class.getResourceAsStream("/nowcoder/sql-practice.json"));
                 var reader = new InputStreamReader(in, StandardCharsets.UTF_8)) {
                for (Fixture f : new Gson().fromJson(reader, Fixture[].class)) {
                    var inputs = new LinkedHashMap<String,SqlJudge.Input>();
                    var grids = new ArrayList<List<InterviewLesson.Grid>>();
                    for (Source table : f.sources()) {
                        if (inputs.putIfAbsent(table.name(), table.input()) != null)
                            throw new IllegalArgumentException(table.name());
                        var rows = table.input().rows();
                        if (rows.size() != 2 || rows.stream().anyMatch(List::isEmpty)
                                || table.columns().isEmpty()
                                || rows.stream().flatMap(List::stream)
                                        .anyMatch(row -> row.size() != table.columns().size()))
                            throw new IllegalArgumentException("样例不匹配 " + f.id());
                        grids.add(rows.stream().map(r -> grid(table.name(), table.columns(), r)).toList());
                    }
                    var task = new SqlJudge.Task(List.copyOf(inputs.keySet()), f.expected());
                    var expected = f.expected().stream().map(t -> grid("预期结果", t.cols(), t.rows())).toList();
                    var exercise = new SqlExercise(f.id(), f.prompt(), f.query(), task, inputs, grids, expected);
                    if (!f.id().matches("nc-[a-f0-9]{12}-[a-z0-9-]+") || expected.size() != 2
                            || exercises.putIfAbsent(f.id(), exercise) != null)
                        throw new IllegalArgumentException(f.id());
                }
            } catch (IOException e) { throw new UncheckedIOException(e); }
            return Collections.unmodifiableMap(exercises);
        }
    }

    private static InterviewLesson.Grid grid(String name, List<String> fields, List<List<JsonElement>> rows) {
        return new InterviewLesson.Grid(name, fields,
                rows.stream().map(r -> r.stream().map(SqlJudge::display).toList()).toList());
    }
    static SqlExercise find(String id) { return Objects.requireNonNull(Examples.ALL.get(id), id); }
    static Collection<SqlExercise> nowcoder() { return Examples.ALL.values(); }
}
