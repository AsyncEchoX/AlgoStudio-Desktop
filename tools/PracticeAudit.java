import cn.algostudio.core.Example;
import cn.algostudio.library.Catalog;
import cn.algostudio.library.CodeTop;
import cn.algostudio.library.PracticeAnswers;
import cn.algostudio.library.RandomInputs;
import java.io.BufferedReader;
import java.io.InputStreamReader;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.LinkedHashSet;
import java.util.List;
import java.util.Random;

/** Exercise the desktop practice judge directly. Run from the repository root with JDK 21. */
public final class PracticeAudit {
    private static final Path REPORT = Path.of("docs/reports/portable/practice.tsv");
    private static final int[] RANKS = {
            16, 35, 37, 42, 58, 70, 86, 87, 142, 161, 180, 208, 234, 239, 347, 359, 422, 445, 461,
            485, 487, 540, 542, 562, 606, 642, 689, 693, 698, 726, 783, 795, 807, 818, 823, 838, 843,
            849, 876, 879, 891, 898, 928, 937, 956, 992, 998, 1042, 1082, 1088, 1090, 1101, 1103,
            1125, 1126, 1136, 1148
    };

    private static void check(boolean ok, String where) {
        if (!ok) throw new AssertionError(where);
    }

    private static void standardOutput() {
        int count = 0, rejected = 0, probes = 0;
        // Some of these strings are valid for particular problems. They must never crash the grader.
        var candidates = List.of("", "[]", "0", "1", "-1", "[0]", "[1]", "[0,1]", "[1,0]", "[1,2,3]",
                "[1,0,2]", "[0,1,2,3]", "[[0,0]]", "[[1,1]]", "[[]]", "1e", "[1,,2]", "[", "[[", "[[]",
                "[1,]", "-", "NaN", "Infinity", "[NaN]", "[x,y", "[1]extra", "1e99999999", "0 0 0", "[1.01]");
        for (var lesson : Catalog.all()) for (var example : lesson.examples()) {
            var id = lesson.id();
            String answer = example.expected();
            check(PracticeAnswers.matches(id, example, answer + "\r\n"), id);
            count++;
            for (var other : List.of("Unrelated output: " + answer, answer + "\nDiagnostic",
                    answer + "\n" + answer + "\nUnrelated output")) {
                check(!PracticeAnswers.matches(id, example, other), id + " accepted unrelated text");
                rejected++;
            }
            for (String candidate : candidates) {
                PracticeAnswers.matches(id, example, candidate);
                probes++;
            }
        }
        check(count == Catalog.expected("samples"), "sample coverage");
        System.out.printf("%d accepted examples, %d rejected extra outputs, %d parser probes%n",
                count, rejected, probes);
    }

    private static String compare() throws Exception {
        var out = new StringBuilder("rank\tmethods\tinputs\tordered_pairs\tdifferent_answers\tstatus\n");
        int pairs = 0, different = 0, inputs = 0;
        for (int rank : RANKS) {
            var entry = CodeTop.atRank(rank).orElseThrow();
            var shared = new LinkedHashSet<String>();
            for (var method : entry.methods()) method.lesson().examples().forEach(ex -> shared.add(ex.input()));
            var rng = new Random(20261229L + rank);
            for (int i = 0; i < 45; i++) shared.add(RandomInputs.generate(entry.originalId(), rng));
            int n = entry.methods().size(), checked = 0, changed = 0;
            for (String input : shared) {
                var values = new String[n];
                for (int i = 0; i < n; i++) {
                    values[i] = entry.methods().get(i).lesson().algorithm().run(input).result();
                }
                // Try each student's method against every other reference, including the reverse direction.
                for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) if (i != j) {
                    var id = entry.methods().get(i).id();
                    check(PracticeAnswers.matches(id, new Example(input, values[i]), values[j]),
                            id + " rejected " + entry.methods().get(j).id() + " for " + input);
                    checked++;
                    if (!values[i].equals(values[j])) changed++;
                }
            }
            out.append(rank).append('\t').append(n).append('\t').append(shared.size()).append('\t')
                    .append(checked).append('\t').append(changed).append("\tPASS\n");
            pairs += checked;
            different += changed;
            inputs += shared.size();
        }
        System.out.printf("%d ranks, %d inputs, %d directed comparisons, %d non-identical answers accepted%n",
                RANKS.length, inputs, pairs, different);
        return out.toString();
    }

    /** Read inert answer strings from verify-practice.py. No submitted code is executed. */
    private static void candidates() throws Exception {
        var reader = new BufferedReader(new InputStreamReader(System.in, StandardCharsets.UTF_8));
        String id = null;
        Example current = null;
        int valid = 0, invalid = 0;
        for (String row; (row = reader.readLine()) != null; ) {
            if (row.startsWith("@")) {
                String[] fields = row.substring(1).split("\t", -1);
                check(fields.length == 4, "malformed case");
                id = fields[0];
                current = Catalog.get(id).examples().get(Integer.parseInt(fields[1]) - 1);
                check(current.input().replace('\n', '|').equals(fields[2]) && current.expected().equals(fields[3]),
                        id + " sample changed");
            } else {
                check(current != null && (row.startsWith("0\t") || row.startsWith("1\t")), "malformed candidate");
                boolean expected = row.charAt(0) == '1';
                String submitted = row.substring(2);
                if (PracticeAnswers.matches(id, current, submitted) != expected) {
                    throw new AssertionError(id + " on " + current.input() + " expected acceptance "
                            + expected + " for " + submitted);
                }
                if (expected) valid++;
                else invalid++;
            }
        }
        check(valid > 0 && invalid > 0, "empty candidate list");
        System.out.printf("%d valid and %d invalid submissions judged correctly%n", valid, invalid);
    }

    public static void main(String[] args) throws Exception {
        if (args.length == 1 && "--candidates".equals(args[0])) {
            candidates();
            return;
        }
        boolean write = args.length == 1 && args[0].equals("--write");
        if (args.length > 0 && !write) throw new IllegalArgumentException("Expected no arguments or --write");
        standardOutput();
        String actual = compare();
        if (write) Files.writeString(REPORT, actual);
        check(actual.equals(Files.readString(REPORT).replace("\r\n", "\n")), "stale " + REPORT);
    }
}
