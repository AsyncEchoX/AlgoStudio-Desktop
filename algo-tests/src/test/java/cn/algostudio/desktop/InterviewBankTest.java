package cn.algostudio.desktop;

import cn.algostudio.core.Language;
import cn.algostudio.library.Catalog;
import java.util.*;
import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.*;
import static cn.algostudio.desktop.NowcoderBank.*;

/** Integrity and ranking tests. These run without a desktop session or a network connection. */
class InterviewBankTest {
    @Test void exactNumberSearchAndCurrentThresholdAreIndependentOfFullCoverage() {
        var rows = NowcoderBank.load();
        var all = rows.scope(YEARS);
        var three = all.entries().stream().filter(search("ＬＣ　３")).toList();
        assertEquals(List.of("lc-3"), three.stream().map(e -> e.task().id()).toList());
        assertEquals(83, three.getFirst().written());
        assertEquals(84, three.getFirst().total());
        assertTrue(search("lc-3").test(three.getFirst()));
        assertFalse(search("lc-33").test(three.getFirst()));
        for (var entry : all.entries()) {
            assertTrue(search(entry.task().id()).test(entry), entry.task().id());
            assertTrue(search(entry.task().heading()).test(entry), entry.task().name());
        }
        var live = rows.scope(YEARS, WRITTEN, ALL_FAMILIES);
        assertEquals(177, live.entries().stream().filter(e -> e.count() >= THRESHOLD).count());
        assertEquals(38, live.entries().stream().filter(e -> e.count() >= THRESHOLD
                && e.task().kind() == Kind.NEW).count());
        assertTrue(live.entries().stream().anyMatch(e -> e.count() < THRESHOLD && e.total() >= THRESHOLD));
        assertEquals(972, all.entries().stream().filter(e -> e.task().kind() == Kind.NEW).count());
        assertEquals(1148, all.entries().stream().filter(e -> e.count() >= THRESHOLD).count());
    }

    @Test void rejectDuplicateSourceContentOrRepeatedTopicWithinOneReport() {
        var first = new String[]{"NC0001","2025-10-02","甲","开发","二面","/discuss/12345","","a".repeat(64)};
        var again = new String[]{"NC0002","2026-01-02","甲","开发","二面","/discuss/12346","","a".repeat(64)};
        var topics = List.<String[]>of(new String[]{"case","例题","排序","SEEN","","","","","算法"});
        var hit = new String[]{"NC0001","case","5-7",WRITTEN};
        var another = new String[]{"NC0001","case","9","口述解题"};
        assertDoesNotThrow(() -> new NowcoderBank(List.<String[]>of(first), topics, List.<String[]>of(hit), 1));
        assertThrows(IllegalArgumentException.class, () -> new NowcoderBank(List.of(first, again),
                topics, List.<String[]>of(hit), 2));
        assertThrows(IllegalArgumentException.class, () -> new NowcoderBank(List.<String[]>of(first),
                topics, List.of(hit, another), 1));
    }

    @Test void companyAndComparisonTablesAreOrderedByOfficialFrequency() {
        var ranking = CompanyRanking.load();
        assertEquals(22, ranking.companies().size());
        assertEquals(5081, ranking.rowCount());
        assertEquals(1160, ranking.questionCount());
        var seen = new HashSet<String>();
        for (var company : ranking.companies()) {
            int last = Integer.MAX_VALUE, position = 0;
            for (var row : company.rows()) {
                assertEquals(++position, row.rank());
                assertTrue(row.frequency() <= last && row.frequency() > 0, company.name());
                last = row.frequency();
                assertTrue(row.matches("#" + row.rank()));
                String key = row.problem().key();
                var cross = ranking.across(key);
                assertTrue(cross.contains(row));
                if (!seen.add(key)) continue;
                int previous = Integer.MAX_VALUE;
                for (var x : cross) {
                    assertEquals(key, x.problem().key());
                    assertTrue(x.frequency() <= previous, key);
                    previous = x.frequency();
                }
            }
        }
        assertEquals(ranking.questionCount(), seen.size());
    }

    @Test void everyFilterReranksByCurrentDistinctReports() {
        var bank = NowcoderBank.load();
        assertEquals(3000, bank.size());
        assertEquals(Set.of("2024", "2025", "2026"), Set.copyOf(bank.years()));
        checkOrder(bank);
    }

    static void checkOrder(NowcoderBank bank) {
        var full = bank.scope(YEARS);
        var sourceCounts = new HashMap<String,Integer>();
        var bySource = new HashMap<String,List<String>>();
        for (var entry : full.entries()) {
            var distinct = new HashSet<String>();
            for (var e : entry.sources()) {
                assertTrue(distinct.add(e.report().id()), entry.task().id());
                bySource.computeIfAbsent(e.report().id(), k -> new ArrayList<>()).add(entry.task().name());
            }
            assertEquals(distinct.size(), entry.total());
            assertEquals(entry.sources().stream().filter(e -> WRITTEN.equals(e.mode())).count(), entry.written());
            sourceCounts.put(entry.task().id(), entry.total());
        }
        for (var report : full.reports())
            assertEquals(bySource.getOrDefault(report.id(), List.of()), bank.tasksFor(report));
        assertEquals(bank.questionCount(), sourceCounts.size());
        var years = new ArrayList<>(bank.years());
        years.add(YEARS);
        for (String year : years) for (String mode : MODES) {
            var expected = new HashMap<String,Integer>();
            for (var all : full.entries()) for (var hit : all.sources())
                if (hit.matches(mode) && (YEARS.equals(year) || year.equals(String.valueOf(hit.report().date().getYear()))))
                    expected.merge(all.task().id(), 1, Integer::sum);
            for (var family : bank.families()) {
                var subset = bank.scope(year, mode, family);
                assertEquals(full.entries().stream().filter(e -> expected.containsKey(e.task().id()))
                        .filter(e -> family.equals(ALL_FAMILIES) || family.equals(e.task().family())).count(),
                        subset.entries().size());
                int previous = Integer.MAX_VALUE, previousGlobal = Integer.MAX_VALUE;
                var seen = new HashSet<String>();
                for (var entry : subset.entries()) {
                    var id = entry.task().id();
                    assertTrue(seen.add(id));
                    assertEquals(expected.get(id).intValue(), entry.count(), id);
                    assertEquals(sourceCounts.get(id).intValue(), entry.total(), id);
                    assertTrue(entry.count() < previous ||
                            (entry.count() == previous && entry.total() <= previousGlobal), id);
                    previous = entry.count();
                    previousGlobal = entry.total();
                }
            }
        }
    }

    @Test void distinguishExtraRowsFromTwoIndependentInputTables() {
        var variants = SqlExercise.nowcoder();
        assertTrue(variants.stream().anyMatch(SqlExercise::appendOnly));
        assertTrue(variants.stream().anyMatch(lesson -> !lesson.appendOnly()));
        for (var lesson : variants) {
            boolean appended = true;
            for (var input : lesson.inputs().values()) {
                // Compare the original rows without depending on the desktop JSON library.
                List<? extends List<?>> samples = input.rows();
                assertEquals(2, samples.size(), lesson.id());
                List<?> a = samples.getFirst();
                List<?> b = samples.getLast();
                for (int row = 0; row < a.size(); row++) {
                    if (row >= b.size() || !a.get(row).equals(b.get(row))) appended = false;
                }
            }
            assertEquals(appended, lesson.appendOnly(), lesson.id());
        }
    }

    @Test void openjdkReferencesStayWithinTheSourceTree() {
        String root = "https://github.com/openjdk/jdk21u/blob/master/";
        assertTrue(NowcoderGuide.referenceAllowed(root + "src/java.base/share/classes/java/lang/Thread.java"));
        assertTrue(NowcoderGuide.referenceAllowed("https://github.com/openjdk/jdk/blob/jdk-21%2B35/src/hotspot/share/oops/markWord.hpp"));
        assertTrue(NowcoderGuide.referenceAllowed("https://doc.qt.io/qt-6/signalsandslots.html"));
        assertFalse(NowcoderGuide.referenceAllowed("https://doc.qt.io.example.org/"));
        assertFalse(NowcoderGuide.referenceAllowed(root + "%2f..%2f"));
        assertFalse(NowcoderGuide.referenceAllowed(root + "../.."));
        assertFalse(NowcoderGuide.referenceAllowed(root + "a?x=b"));
        assertFalse(NowcoderGuide.referenceAllowed(root + "%2E%2E/other"));
        assertFalse(NowcoderGuide.referenceAllowed("https://github.com/example/other/blob/main/file"));
    }

    @Test void everyQualifyingQuestionHasAnExistingOrNewLesson() {
        var bank = NowcoderBank.load();
        var exerciseIds = new HashSet<String>();
        for (var entry : bank.scope(YEARS).entries()) {
            var task = entry.task();
            switch (task.kind()) {
                case ALGO -> {
                    for (var lang : Language.values()) assertNotNull(Catalog.get(task.target(), lang), task.name());
                }
                case INTERVIEW -> assertNotNull(InterviewLesson.find(task.target()), task.name());
                case SEEN -> assertTrue(entry.total() < THRESHOLD, task.name());
                case NEW -> {
                    assertTrue(entry.total() >= THRESHOLD, task.name());
                    assertEquals(task.id(), task.target());
                    var guide = NowcoderGuide.load(task.target());
                    if (guide.reference() != null && !guide.reference().isBlank())
                        assertTrue(NowcoderGuide.referenceAllowed(guide.reference()), guide.reference());
                    assertFalse(guide.examples().isEmpty(), task.name());
                    assertEquals(guide.examples().size(), guide.variants().size(), task.name());
                    for (var ex : guide.examples()) {
                        assertNotNull(ex.language(), task.name());
                        assertEquals(ex, guide.example(ex.variant()));
                        assertFalse(ex.checks().isEmpty());
                        assertTrue(ex.steps().size() >= 3);
                        var lines = ex.code().lines().toList();
                        for (var step : ex.steps()) {
                            assertTrue(step.line() >= 1 && step.line() <= lines.size(), task.name());
                            assertFalse(lines.get(step.line() - 1).isBlank());
                            assertFalse(step.text().isBlank());
                            assertNotNull(step.picture());
                        }
                        if (ex.sql()) {
                            assertTrue(exerciseIds.add(ex.exercise()), task.name());
                            var practice = SqlExercise.find(ex.exercise());
                            assertEquals(2, practice.expected().size());
                            assertNotEquals(practice.expected().getFirst(), practice.expected().getLast());
                            var other = SqlJudge.compare(practice.task().expected().getFirst(),
                                    practice.task().expected().getLast());
                            assertFalse(other.differences().isEmpty());
                        } else {
                            assertEquals(NowcoderGuide.Syntax.JAVA, ex.language());
                            assertNull(ex.exercise());
                        }
                    }
                }
            }
        }
        assertEquals(SqlExercise.nowcoder().size(), exerciseIds.size());
    }
}
