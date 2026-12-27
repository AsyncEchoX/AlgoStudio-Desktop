package cn.algostudio.library;

import cn.algostudio.core.*;
import java.math.BigInteger;
import java.util.*;
import java.util.regex.Pattern;
import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.*;

/** Reference implementations use enumeration by masks, positional permutations or frontiers. */
class RecursionReferenceTest {
    private final Random random = new Random(77_2026L);
    private static final Pattern ITEMS = Pattern.compile("\\[[^\\[\\]]*\\]");

    private String run(String id, String input) throws Exception {
        Trace trace = Catalog.get(id).algorithm().run(input);
        int depth = 0;
        for (int i = 0; i < trace.size(); i++) {
            Frame f = trace.at(i);
            if (f.op() == Op.ENTER_FUNCTION) depth++;
            if (f.op() == Op.RETURN_FUNCTION && depth > 0) depth--;
            assertEquals(depth, f.stack().size(), id + " step " + i);
        }
        assertEquals(0, depth);
        return trace.result();
    }

    private void assertFamily(Set<String> expected, String actual) {
        if (actual.equals("[]")) {
            assertEquals(Set.of(), expected);
            return;
        }
        List<String> items = ITEMS.matcher(actual).results().map(m -> m.group()).toList();
        assertEquals(items.size(), new HashSet<>(items).size(), "重复答案");
        assertEquals(expected, new HashSet<>(items));
    }

    @Test void entireNumericRecursionDomain() throws Exception {
        BigInteger acc = BigInteger.ONE;
        for (int n = 0; n <= 20; n++) {
            if (n > 0) acc = acc.multiply(BigInteger.valueOf(n));
            assertEquals(acc.toString(), run("factorial", Integer.toString(n)));
        }
        long first = 0, second = 1;
        for (int n = 0; n <= 30; n++) {
            assertEquals(Long.toString(first), run("fibonacci", Integer.toString(n)));
            long sum = first + second;
            first = second;
            second = sum;
        }
        assertThrows(IllegalArgumentException.class, () -> run("factorial", "21"));
        assertThrows(IllegalArgumentException.class, () -> run("fibonacci", "-1"));
    }

    private static boolean advance(int[] a) {
        int i = a.length - 2;
        while (i >= 0 && a[i] >= a[i + 1]) i--;
        if (i < 0) return false;
        int j = a.length - 1;
        while (a[j] <= a[i]) j--;
        int tmp = a[i]; a[i] = a[j]; a[j] = tmp;
        for (int l = i + 1, r = a.length - 1; l < r; l++, r--) {
            tmp = a[l]; a[l] = a[r]; a[r] = tmp;
        }
        return true;
    }

    private Set<String> permutations(int[] values) {
        int[] a = values.clone();
        Arrays.sort(a);
        Set<String> expected = new LinkedHashSet<>();
        do { expected.add(Arrays.toString(a)); } while (advance(a));
        return expected;
    }

    @Test void randomPermutationsAndSubsets() throws Exception {
        for (int trial = 0; trial < 24; trial++) {
            int[] values = random.ints(-9, 10).distinct().limit(trial == 0 ? 5 : random.nextInt(5)).toArray();
            assertFamily(permutations(values), run("permute", Arrays.toString(values)));
            Set<String> expected = new HashSet<>();
            for (int mask = 0; mask < 1 << values.length; mask++) {
                List<Integer> sub = new ArrayList<>();
                for (int i = 0; i < values.length; i++) if ((mask & (1 << i)) != 0) sub.add(values[i]);
                expected.add(sub.toString());
            }
            assertFamily(expected, run("subsets", Arrays.toString(values)));
            int[] repeated = random.ints(random.nextInt(6), -2, 2).toArray();
            assertEquals(permutations(repeated).toString(), run("permute-unique", Arrays.toString(repeated)));
        }
        assertThrows(IllegalArgumentException.class, () -> run("permute", "3 3"));
        assertThrows(IllegalArgumentException.class, () -> run("subsets", "3 3"));
    }

    @Test void randomCombinationSumsByMixedRadixCounting() throws Exception {
        for (int trial = 0; trial < 35; trial++) {
            int target = random.nextInt(13);
            int[] a = random.ints(1, 9).distinct().limit(random.nextInt(5)).sorted().toArray();
            int possibilities = 1;
            for (int x : a) possibilities *= target / x + 1;
            Set<String> expected = new HashSet<>();
            for (int code = 0; code < possibilities; code++) {
                int state = code, sum = 0;
                List<Integer> use = new ArrayList<>();
                for (int x : a) {
                    int radix = target / x + 1;
                    int copies = state % radix;
                    state /= radix;
                    for (int i = 0; i < copies; i++) use.add(x);
                    sum += copies * x;
                }
                if (sum == target) expected.add(use.toString());
            }
            assertFamily(expected, run("combination-sum", Arrays.toString(a) + "\n" + target));
        }
        assertThrows(IllegalArgumentException.class, () -> run("combination-sum", "0 2 3\n5"));
    }

    @Test void everyBracketMask() throws Exception {
        for (int n = 1; n <= 5; n++) {
            List<String> result = new ArrayList<>();
            for (int mask = 0; mask < 1 << (2*n); mask++) {
                StringBuilder s = new StringBuilder();
                int balance = 0;
                for (int i = 2*n - 1; i >= 0 && balance >= 0; i--) {
                    boolean open = (mask & (1 << i)) == 0;
                    balance += open ? 1 : -1;
                    s.append(open ? '(' : ')');
                }
                if (balance == 0 && s.length() == 2*n) result.add(s.toString());
            }
            assertEquals(result.toString(), run("parentheses", "" + n));
        }
    }

    @Test void phoneKeysByIterativeCartesianProduct() throws Exception {
        String[] keys = {"abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz"};
        for (int trial = 0; trial < 28; trial++) {
            StringBuilder input = new StringBuilder();
            List<String> result = List.of("");
            for (int i = random.nextInt(1, 4); i > 0; i--) {
                int d = random.nextInt(keys.length);
                input.append(d + 2);
                List<String> next = new ArrayList<>();
                for (String s : result) for (char ch : keys[d].toCharArray()) next.add(s + ch);
                result = next;
            }
            assertEquals(result.toString(), run("phone", input.toString()));
        }
        assertEquals("[]", run("phone", "\"\""));
        assertThrows(IllegalArgumentException.class, () -> run("phone", "201"));
    }

    @Test void palindromeCutsBySeparatorMasks() throws Exception {
        for (int trial = 0; trial < 30; trial++) {
            StringBuilder input = new StringBuilder();
            for (int i = random.nextInt(1, 8); i > 0; i--) input.append((char)('a' + random.nextInt(3)));
            Set<String> expected = new HashSet<>();
            for (int separators = 0; separators < (1 << (input.length() - 1)); separators++) {
                List<String> pieces = new ArrayList<>();
                int start = 0;
                for (int i = 0; i < input.length(); i++) {
                    if (i == input.length() - 1 || (separators & (1 << i)) != 0) {
                        pieces.add(input.substring(start, i + 1));
                        start = i + 1;
                    }
                }
                if (pieces.stream().allMatch(s -> s.equals(new StringBuilder(s).reverse().toString()))) {
                    expected.add(pieces.toString());
                }
            }
            assertFamily(expected, run("palindrome-cut", input.toString()));
        }
    }

    @Test void queensByIndependentColumnPermutations() throws Exception {
        for (int n = 1; n <= 6; n++) {
            int[] p = new int[n];
            Arrays.setAll(p, i -> i);
            List<List<String>> solutions = new ArrayList<>();
            do {
                boolean valid = true;
                for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) {
                    if (Math.abs(p[i]-p[j]) == j-i) valid = false;
                }
                if (valid) {
                    List<String> rows = new ArrayList<>();
                    for (int c : p) rows.add(".".repeat(c) + "Q" + ".".repeat(n-1-c));
                    solutions.add(rows);
                }
            } while (advance(p));
            assertEquals(solutions.toString(), run("n-queens", ""+n));
        }
    }

    private record State(int cell, int mask) {}

    private boolean frontier(char[] a, int width, String target) {
        if (target.isEmpty()) return true;
        Set<State> current = new HashSet<>();
        for (int i = 0; i < a.length; i++) {
            if (a[i] == target.charAt(0)) current.add(new State(i, 1 << i));
        }
        for (int k = 1; k < target.length(); k++) {
            Set<State> next = new HashSet<>();
            for (State s : current) {
                for (int v = 0; v < a.length; v++) {
                    int distance = Math.abs(s.cell / width - v / width) + Math.abs(s.cell % width - v % width);
                    if (distance == 1 && (s.mask & (1 << v)) == 0 && a[v] == target.charAt(k)) {
                        next.add(new State(v, s.mask | (1 << v)));
                    }
                }
            }
            current = next;
        }
        return !current.isEmpty();
    }

    @Test void wordSearchByFrontiers() throws Exception {
        for (int trial = 0; trial < 80; trial++) {
            int width = random.nextInt(1, 4), height = random.nextInt(1,4);
            char[] board = new char[width * height];
            StringJoiner rows = new StringJoiner(" ");
            for (int i = 0; i < board.length; i++) {
                board[i] = (char)('A' + random.nextInt(3));
                if (i % width == width - 1) rows.add(new String(board, i+1-width, width));
            }
            StringBuilder target = new StringBuilder();
            for (int i = random.nextInt(7); i > 0; i--) target.append((char)('A' + random.nextInt(3)));
            boolean expected = frontier(board, width, target.toString());
            String input = rows + "\n" + (target.isEmpty() ? "\"\"" : target);
            assertEquals(String.valueOf(expected), run("word-search", input), input);
        }
    }
}
