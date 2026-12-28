package cn.algostudio.library;

import java.util.*;
import java.util.random.RandomGenerator;
import java.util.stream.Collectors;
import java.util.stream.IntStream;

/**
 * Small, reproducible exercises for the visualizer. Construct valid instances directly,
 * including correlated inputs such as a traversal pair or a graph and its source.
 * Nothing is sampled from the examples in the catalog.
 */
public final class RandomInputs {
    private final RandomGenerator random;

    private RandomInputs(RandomGenerator random) {
        this.random = Objects.requireNonNull(random, "需要随机数生成器");
    }

    /** Input in the same text format accepted by the selected lesson's ACM entry. */
    public static String generate(String lessonId, RandomGenerator random) {
        if (lessonId == null) throw new IllegalArgumentException("课程编号不能为空");
        var source = new RandomInputs(random);
        String id = CodeTop.forProblem(lessonId).map(CodeTop.Entry::originalId).orElse(lessonId);
        return source.sample(id);
    }

    private String sample(String id) {
        return switch (id) {
            // Use identical generators for lessons that share a comparison input.
            case "bubble", "selection", "insertion", "merge", "quick", "heap-sort",
                 "compress", "lis", "next-permutation", "stream-median", "max-subarray",
                 "sort-list", "reverse", "swap-pairs" -> line(values(length(), -5, 12));
            case "linear", "binary", "lower", "upper", "range-search" -> search();
            case "rotated", "rotated-min" -> rotated(id.equals("rotated"));
            case "dedup" -> line(sorted(length(), false));
            case "median-two", "merge-arrays", "merge-lists" ->
                lines(line(sorted(pick(2, 5), false)), line(sorted(pick(2, 5), false)));
            case "sorted-bst" -> line(sorted(length(), true));
            case "kth-largest", "kth-largest-heap", "remove-nth", "reverse-k", "rotate",
                 "window-max", "window-slow", "fixed-window" -> ranked(id);
            case "move-zero", "sort-colors", "find-duplicate", "top-frequency",
                 "longest-sequence", "majority-element", "first-missing", "single-number" -> frequency(id);
            case "product-except", "max-product" -> line(values(length(), -3, 3));
            case "two-sum", "three-sum", "subarray-k", "min-subarray" -> sums(id);
            case "prefix", "difference", "fenwick", "segment-tree" -> ranges(id);
            case "heap-ops" -> heap();
            case "hash-editor" -> hashTable();
            case "prefix-grid", "rotate-image", "matrix-zeroes", "spiral-matrix",
                 "search-matrix", "search-matrix-ii", "min-path", "oranges", "islands" -> matrix(id);

            case "daily" -> line(values(length(), 66, 82));
            case "histogram", "container", "rain" -> line(values(length(), 0, 9));
            case "min-stack" -> minStack();
            case "next-greater" -> nextGreater();
            case "lru" -> cache();
            case "array-editor", "list-editor", "double-editor", "ring-editor",
                 "stack-editor", "queue-editor", "deque-editor" -> editor(id);
            case "cycle", "cycle-entry", "palindrome-list", "random-copy", "intersection",
                 "merge-k-lists", "add-lists" -> linked(id);

            case "preorder", "inorder", "postorder", "level", "depth", "diameter", "invert",
                 "right-view", "flatten", "symmetric", "build-tree", "kth-bst", "valid-bst",
                 "path-sum", "path-count", "max-path", "lca" -> tree(id);
            case "bst", "avl", "red-black" -> treeOperations();
            case "compression" -> compression();
            case "dfs", "bfs", "dijkstra", "bellman-ford", "floyd", "prim", "kruskal",
                 "union-find", "courses", "topological" -> graph(id);

            case "unique", "partition", "valid-brackets", "valid-parens-length",
                 "kmp", "anagrams", "min-cover", "group-anagrams", "decode-string",
                 "trie", "edit", "lcs", "longest-palindrome", "palindrome-cut",
                 "word-break", "word-search" -> strings(id);
            case "add-strings", "multiply-strings" -> lines(decimal(6), decimal(5));
            case "integer-sqrt" -> number(2, 200_000);
            case "kth-from-end" -> {
                int n = length();
                yield lines(line(values(n, 1, 20)), pick(1, n));
            }
            case "dedup-list", "dedup-list-all" -> {
                int[] a = values(length(), -2, 3);
                Arrays.sort(a);
                yield line(a);
            }
            case "reverse-between" -> {
                int n = length(), left = pick(1, n-1);
                yield lines(line(values(n, -4, 15)), line(left, pick(left+1, n)));
            }
            case "reorder-list" -> line(values(length(), -4, 15));
            case "zigzag-level", "tree-width", "balanced-tree" -> tree(id);
            case "path-sum-list" -> tree("path-sum");
            case "sum-root-numbers" -> {
                int[] digits = values(pick(4, 8), 0, 9);
                yield encode(shape(digits, 0, digits.length));
            }
            case "find-peak" -> peakInput();
            case "common-prefix" -> {
                String prefix = word("abcd", pick(0, 4));
                yield String.join(" ", prefix+word("abdef", 3), prefix+word("abc", 2),
                        prefix+word("abcdef", pick(1, 4)));
            }
            case "compare-version" -> {
                int first = pick(0, 9), second = pick(0, 30);
                yield lines(first+".0"+second+"."+pick(0, 6),
                        "0"+first+"."+(second+pick(0, 1))+"."+pick(0, 6));
            }
            case "reverse-words" -> word("abcdef", 4)+"  "+word("pqrst", pick(1, 4))+" "+decimal(3);
            case "parse-int" -> (random.nextBoolean() ? "-" : "+") + "0".repeat(pick(0, 2))
                    + decimal(12) + (random.nextBoolean() ? "end" : "");
            case "calculator-ii" -> number(1, 80) + (random.nextBoolean() ? " + " : " - ")
                    + pick(1, 30) + " / " + pick(1, 7) + " * " + pick(1, 9) + " + " + pick(0, 9);
            case "two-stack-queue" -> "push "+pick(0, 9)+" push "+pick(1, 9)
                    +" peek pop push "+pick(-3, 8)+" pop empty peek pop empty";
            case "restore-ip" -> IntStream.range(0, 4).mapToObj(i -> number(0, 255)).collect(Collectors.joining());
            case "maximal-square" -> matrix("islands");
            case "max-island" -> matrix(id);
            case "rand10" -> {
                // Every possible rejection chain is completed by at most four consecutive ones.
                int[] rolls = values(8, 1, 7);
                Arrays.fill(rolls, 4, 8, 1);
                yield line(rolls);
            }
            case "largest-number" -> line(values(pick(3, 7), 0, 99));
            case "repeated-subarray" -> {
                int[] a = values(pick(4, 7), 0, 4), b = values(pick(5, 9), 0, 4);
                int start = pick(0, b.length-2);
                System.arraycopy(a, pick(0, a.length-2), b, start, 2);
                yield lines(line(a), line(b));
            }
            case "factorial" -> number(3, 10);
            case "fibonacci" -> number(4, 11);
            case "n-queens" -> number(1, 5);
            case "parentheses" -> number(1, 4);
            case "phone" -> word("23456789", pick(2, 3));
            case "combine" -> {
                int n = pick(4, 7);
                yield lines(n, pick(1, Math.min(3, n - 1)));
            }
            case "subsets" -> line(distinct(pick(3, 5), 1, 12));
            case "permute" -> line(distinct(pick(3, 4), 1, 10));
            case "permute-unique" -> {
                int[] a = distinct(pick(3, 5), 1, 10);
                a[0] = a[pick(1, a.length-1)];
                yield line(a);
            }
            case "combination-sum", "coin-change", "coin-count" -> {
                int[] a = distinct(pick(3, 4), 1, 7);
                yield lines(line(a), pick(5, id.equals("combination-sum") ? 11 : 14));
            }

            case "merge-intervals", "non-overlap" -> intervals();
            case "cookies" -> lines(line(values(pick(3, 6), 1, 6)), line(values(pick(3, 6), 1, 6)));
            case "gas-station" -> gas();
            case "jump", "jump2" -> jumps();
            case "climb-cost", "rob", "rob-opt", "rob-rec", "rob-memo", "rob-cycle" ->
                line(values(pick(5, 8), 0, 15));
            case "climb" -> number(4, 13);
            case "squares" -> number(5, 20);
            case "triangle" -> number(4, 9);
            case "unique-paths" -> lines(pick(3, 6), pick(3, 6));
            case "partition-equal" -> partition();
            case "knapsack-01", "knapsack-full" -> {
                int n = pick(3, 5);
                yield lines(line(values(n, 1, 5)), line(values(n, 1, 15)), pick(5, 10));
            }
            case "stock-once", "stock-unlimited", "stock-cooldown", "stock-two",
                 "stock-k", "stock-fee" -> prices(id);
            default -> throw new IllegalArgumentException("未找到课程 " + id);
        };
    }

    private String decimal(int maxDigits) {
        return number(1, 9) + word("0123456789", pick(0, maxDigits-1));
    }

    private String peakInput() {
        int[] a = values(length(), -8, 8);
        for (int i=1; i<a.length; i++) if (a[i]==a[i-1]) a[i]++;
        return line(a);
    }

    private int pick(int low, int high) { return random.nextInt(low, high + 1); }
    private int length() { return pick(6, 9); }
    private String number(int low, int high) { return Integer.toString(pick(low, high)); }

    private static String lines(Object... values) {
        return Arrays.stream(values).map(String::valueOf).collect(Collectors.joining("\n"));
    }

    private static String line(int... values) {
        if (values.length == 0) return "[]";
        return Arrays.stream(values).mapToObj(Integer::toString).collect(Collectors.joining(" "));
    }

    private static String grid(int[][] a) {
        return Arrays.stream(a).map(RandomInputs::line).collect(Collectors.joining(";"));
    }

    private int[] values(int n, int lo, int hi) {
        int[] a = new int[n];
        for (int i = 0; i < n; i++) a[i] = pick(lo, hi);
        return a;
    }

    private int[] shuffle(int[] a) {
        for (int i = a.length - 1; i > 0; i--) {
            int j = pick(0, i);
            int x = a[i]; a[i] = a[j]; a[j] = x;
        }
        return a;
    }

    private int[] distinct(int n, int lo, int hi) {
        int[] pool = IntStream.rangeClosed(lo, hi).toArray();
        if (n > pool.length) throw new IllegalArgumentException("候选范围不足");
        return Arrays.copyOf(shuffle(pool), n);
    }

    private int[] sorted(int n, boolean strict) {
        int[] a = strict ? distinct(n, -6, 18) : values(n, -4, 9);
        Arrays.sort(a);
        return a;
    }

    private String search() {
        int[] a = values(length(), -4, 12);
        int x = a[0];
        a[1] = x;
        Arrays.sort(a);
        // Repeated targets demonstrate the difference between lower and upper bounds.
        return lines(line(a), pick(0, 3) == 0 ? pick(-5, 13) : x);
    }

    private String rotated(boolean withTarget) {
        int[] a = sorted(length(), true);
        int offset = pick(1, a.length - 1);
        int[] b = new int[a.length];
        for (int i = 0; i < b.length; i++) b[i] = a[(i + offset) % a.length];
        if (!withTarget) return line(b);
        return lines(line(b), pick(0, 3) == 0 ? a[0] - 1 : b[random.nextInt(b.length)]);
    }

    private String ranked(String id) {
        int n = length();
        int k = switch (id) {
            case "rotate" -> pick(1, 2 * n - 1);
            case "remove-nth", "kth-largest", "kth-largest-heap" -> pick(1, n);
            default -> pick(2, Math.min(4, n - 1));
        };
        return lines(line(values(n, -5, 13)), k);
    }

    private String frequency(String id) {
        int n = length();
        int[] a = values(n, 1, 8);
        switch (id) {
            case "move-zero" -> { a[0] = 0; a[1] = 0; }
            case "sort-colors" -> {
                a = values(n, 0, 2);
                a[0] = 0; a[1] = 1; a[2] = 2;
            }
            case "find-duplicate" -> {
                for (int i = 0; i < n-1; i++) a[i] = i+1;
                a[n-1] = pick(1, n-1);
            }
            case "top-frequency" -> {
                a[1] = a[0]; a[2] = a[0]; a[3] = a[0] + 1;
                return lines(line(shuffle(a)), pick(1, Math.min(3, (int) Arrays.stream(a).distinct().count())));
            }
            case "longest-sequence" -> {
                int first = pick(-5, 6);
                for (int i = 0; i < 4; i++) a[i] = first + i;
            }
            case "majority-element" -> Arrays.fill(a, 0, n/2 + 1, a[0]);
            case "first-missing" -> {
                a[0] = 1; a[1] = pick(-4, 0); a[2] = n + 1;
            }
            case "single-number" -> {
                int pairs = pick(2, 4);
                int[] pool = distinct(pairs + 1, -7, 12);
                a = new int[2 * pairs + 1];
                for (int i = 0; i < a.length; i++) a[i] = pool[i / 2];
            }
            default -> throw new AssertionError(id);
        }
        return line(shuffle(a));
    }

    private String sums(String id) {
        int n = length();
        int[] a = id.equals("min-subarray") ? values(n, 1, 6) : values(n, -6, 7);
        if (id.equals("three-sum")) {
            a[2] = -a[0]-a[1];
            return line(shuffle(a));
        }
        if (id.equals("two-sum")) {
            int target = a[0] + a[1];
            return lines(line(shuffle(a)), target);
        }
        int left = pick(0, n - 3), right = pick(left + 2, n);
        return lines(line(a), Arrays.stream(a, left, right).sum());
    }

    private String ranges(String id) {
        int n = length(), l = pick(0, n-3), r = pick(l+2, n);
        int[] a = values(n, -5, 10);
        if (id.equals("prefix")) return lines(line(a), line(l, r));
        if (id.equals("difference")) {
            StringJoiner ops = new StringJoiner(";");
            for (int i = 0; i < 3; i++) {
                int from = pick(0, n-1);
                int delta = pick(1, 5) * (random.nextBoolean() ? 1 : -1);
                ops.add(line(from, pick(from+1, n), delta));
            }
            return lines(line(a), ops);
        }
        // Fenwick and segment-tree query commands use inclusive endpoints.
        int at = pick(l, r-1);
        String query = line(0, l, r-1);
        return lines(line(a), String.join(";", query, line(1, at, a[at] + pick(1, 6)), query, line(0, 0, n-1)));
    }

    private String matrix(String id) {
        int rows = pick(3, 4), cols = id.equals("rotate-image") ? rows : pick(3, 5);
        int[][] m = new int[rows][cols];
        int running = pick(-6, 1);
        for (int i = 0; i < rows; i++) {
            for (int j = 0; j < cols; j++) {
                m[i][j] = switch (id) {
                    case "islands", "max-island" -> pick(0, 1);
                    case "oranges" -> pick(0, 5) == 0 ? 0 : 1;
                    case "search-matrix" -> running += pick(1, 3);
                    case "search-matrix-ii" -> Math.max(i == 0 ? 0 : m[i-1][j],
                        j == 0 ? 0 : m[i][j-1]) + pick(1, 4);
                    case "prefix-grid" -> pick(-3, 7);
                    default -> pick(1, 9);
                };
            }
        }
        switch (id) {
            case "islands", "max-island" -> {
                m[0][0] = 1; m[0][1] = 1; m[1][0] = 0; m[rows-1][cols-1] = 1;
                if (id.equals("max-island")) return grid(m);
                return grid(m).replace(" ", "").replace(';', ' ');
            }
            case "oranges" -> {
                m[0][0] = 2; m[0][1] = 1;
                if (random.nextBoolean()) m[rows-1][cols-1] = 2;
            }
            case "matrix-zeroes" -> {
                m[random.nextInt(rows)][random.nextInt(cols)] = 0;
                if (random.nextBoolean()) m[0][random.nextInt(cols)] = 0;
            }
            case "search-matrix", "search-matrix-ii" -> {
                int target = m[random.nextInt(rows)][random.nextInt(cols)];
                if (pick(0, 3) == 0) target = m[rows-1][cols-1] + 1;
                return lines(grid(m), target);
            }
            case "prefix-grid" -> {
                int r = pick(0, rows-2), c = pick(0, cols-2);
                return lines(grid(m), line(r, c, pick(r+1, rows), pick(c+1, cols)));
            }
        }
        return grid(m);
    }

    private String minStack() {
        int a = pick(-3, 7), b = a - pick(1, 5);
        return String.join(" ", String.valueOf(a), number(-2, 8), "top", String.valueOf(b),
            "min", "pop", "min", number(-4, 8), "top", "min");
    }

    /** Every removal has a known predecessor insertion, even for an empty initial structure. */
    private String heap() {
        int[] a = values(length(), -5, 12);
        boolean min = random.nextBoolean();
        String mode = min ? "min" : "max";
        int x = min ? pick(-12, -6) : pick(13, 19);
        return switch (pick(0, 4)) {
            case 0 -> lines(line(a), mode);
            case 1 -> lines(line(a), mode, "build");
            case 2 -> lines(line(a), mode, "top", "push " + x, "pop", "top", "drain");
            case 3 -> lines(line(a), mode, "pop", "push " + x, "top", "push " + pick(-6, 10));
            default -> lines("[]", mode, "push " + a[0], "push " + x, "top", "drain", "push " + a[1]);
        };
    }

    private String hashTable() {
        // Four distinct keys in a single bucket, including a negative one, plus one other bucket.
        int b = pick(0, 4);
        int first = b - 5, middle = b, last = b + 5, missing = b + 10;
        int[] v = distinct(6, -9, 25);
        var script = new StringJoiner("\n");
        if (pick(0, 3) == 0) {
            script.add("-").add("put " + first + " " + v[0]).add("put " + middle + " " + v[1]);
        } else {
            script.add(line(first, v[0], middle, v[1], (b + 1) % 5, v[2]));
        }
        script.add("put " + last + " " + v[3]);
        script.add("get " + middle).add("put " + middle + " " + v[4]).add("get " + middle);
        int removed = switch (pick(0, 2)) { case 0 -> first; case 1 -> middle; default -> last; };
        script.add("remove " + removed).add("get " + removed).add("get " + missing);
        if (random.nextBoolean()) script.add("put " + missing + " " + v[5]);
        return script.toString();
    }

    private String editor(String id) {
        int n = pick(0, 4);
        int[] initial = values(n, -4, 12);
        StringJoiner commands = new StringJoiner("\n");
        commands.add(n == 0 ? "-" : line(initial));
        int[] x = distinct(3, -6, 15);
        switch (id) {
            case "stack-editor", "queue-editor" -> {
                boolean stack = id.equals("stack-editor");
                String insert = stack ? "push " : "offer ";
                String read = stack ? "top" : "peek";
                String take = stack ? "pop" : "poll";
                commands.add(insert + x[0]).add(insert + x[1]);
                if (random.nextBoolean()) commands.add(read);
                commands.add(take).add(read);
                commands.add(insert + x[2]).add(take);
                if (n > 0 && random.nextBoolean()) commands.add(read).add(take);
            }
            case "deque-editor" -> {
                boolean left = random.nextBoolean();
                commands.add("first " + x[0]).add("last " + x[1]);
                commands.add("front").add("back");
                commands.add(left ? "popfirst" : "poplast");
                commands.add((left ? "first " : "last ") + x[2]);
                commands.add(left ? "poplast" : "popfirst");
                commands.add(left ? "back" : "front");
            }
            default -> {
                commands.add("head " + x[0]).add("tail " + x[1]);
                commands.add("insert " + pick(0, n+2) + " " + x[2]);
                commands.add("find " + x[2]);
                boolean reverseFirst = random.nextBoolean();
                if (reverseFirst) commands.add("reverse");
                commands.add("remove " + pick(0, n+2));
                if (!reverseFirst) commands.add("reverse");
                if (random.nextBoolean()) commands.add("find " + pick(20, 30));
            }
        }
        return commands.toString();
    }

    private String nextGreater() {
        int[] a = distinct(length(), 0, 15);
        int[] query = Arrays.copyOf(shuffle(a.clone()), pick(3, 5));
        return lines(line(query), line(a));
    }

    private String cache() {
        int capacity = pick(2, 3);
        int[] keys = distinct(capacity + 1, 1, 9);
        StringJoiner ops = new StringJoiner(";");
        for (int i = 0; i < capacity; i++) ops.add(line(1, keys[i], pick(1, 30)));
        ops.add(line(0, keys[0], 0));             // Refresh the oldest key.
        ops.add(line(1, keys[capacity], pick(1, 30)));
        ops.add(line(0, keys[1], 0));             // This key has been evicted.
        ops.add(line(1, keys[0], pick(31, 50)));
        ops.add(line(0, keys[0], 0));
        return lines(capacity, ops);
    }

    private String linked(String id) {
        int n = pick(4, 7);
        int[] a = values(n, 1, 12);
        return switch (id) {
            case "cycle", "cycle-entry" -> lines(line(a), pick(0, 3) == 0 ? -1 : pick(0, n-2));
            case "random-copy" -> {
                int[] targets = values(n, -1, n-1);
                targets[0] = n-1; targets[1] = -1;
                yield lines(line(a), line(targets));
            }
            case "palindrome-list" -> {
                for (int i = 0; i < n/2; i++) a[n-1-i] = a[i];
                if (random.nextBoolean()) a[n-1] += 1;
                yield line(a);
            }
            case "intersection" -> {
                int[] b = values(pick(2, 4), 1, 12);
                b[0] = a[0]; // Equal values need not be shared nodes.
                yield lines(line(a), line(b), random.nextBoolean() ? line(values(2, 1, 12)) : "[]");
            }
            case "merge-k-lists" -> {
                int k = pick(2, 4);
                StringJoiner lists = new StringJoiner("\n");
                lists.add(String.valueOf(k));
                for (int i = 0; i < k; i++) lists.add(line(sorted(pick(2, 4), false)));
                yield lists.toString();
            }
            case "add-lists" -> {
                int[] x = digits(), y = digits();
                x[0] = pick(5, 9); y[0] = pick(5, 9); // Require at least one carry.
                yield lines(line(x), line(y));
            }
            default -> throw new AssertionError(id);
        };
    }

    private int[] digits() {
        int[] a = values(pick(2, 5), 0, 9);
        a[a.length-1] = pick(1, 9);
        return a;
    }

    private record Node(int value, Node left, Node right) {}

    /** Choosing a root in an inorder slice makes a valid BST whenever the slice is sorted. */
    private Node shape(int[] inorder, int left, int right) {
        if (left == right) return null;
        int mid = right - left >= 4 ? pick(left + 1, right - 2) : pick(left, right - 1);
        return new Node(inorder[mid], shape(inorder, left, mid), shape(inorder, mid + 1, right));
    }

    private static Node mirror(Node n) {
        return n == null ? null : new Node(n.value, mirror(n.right), mirror(n.left));
    }

    private static void preorder(Node n, StringJoiner out) {
        if (n == null) return;
        out.add(String.valueOf(n.value));
        preorder(n.left, out);
        preorder(n.right, out);
    }

    /** Compact BFS: null entries consume parent slots but never add child slots. */
    private static String encode(Node root) {
        Queue<Node> pending = new ArrayDeque<>();
        pending.add(root);
        List<String> result = new ArrayList<>();
        result.add(String.valueOf(root.value));
        while (!pending.isEmpty()) {
            Node n = pending.remove();
            for (Node child : new Node[]{n.left, n.right}) {
                result.add(child == null ? "null" : String.valueOf(child.value));
                if (child != null) pending.add(child);
            }
        }
        while (result.getLast().equals("null")) result.removeLast();
        return String.join(" ", result);
    }

    private int leafSum(Node n) {
        int total = 0;
        while (n != null) {
            total += n.value;
            if (n.left == null) n = n.right;
            else if (n.right == null) n = n.left;
            else n = random.nextBoolean() ? n.left : n.right;
        }
        return total;
    }

    private String tree(String id) {
        int n = length();
        int[] order = distinct(n, -6, 15);
        if (id.equals("valid-bst") || id.equals("kth-bst")) Arrays.sort(order);
        Node root = shape(order, 0, n);
        return switch (id) {
            case "build-tree" -> {
                StringJoiner pre = new StringJoiner(" ");
                preorder(root, pre);
                yield lines(pre, line(order));
            }
            case "lca" -> {
                int[] pair = distinct(2, 0, n-1);
                yield lines(encode(root), order[pair[0]], order[pair[1]]);
            }
            case "path-sum", "path-count" -> lines(encode(root), leafSum(root) + (pick(0, 3) == 0 ? 1 : 0));
            case "kth-bst" -> lines(encode(root), pick(1, n));
            case "valid-bst" -> {
                if (random.nextBoolean()) {
                    // An equal key inside the left subtree violates the strict ancestor constraint.
                    Node bad = new Node(root.value, root.left.left, root.left.right);
                    root = new Node(root.value, bad, root.right);
                }
                yield encode(root);
            }
            case "symmetric" -> {
                Node left = shape(order, 0, pick(2, 4));
                Node right = mirror(left);
                if (random.nextBoolean()) right = new Node(right.value + 1, right.left, right.right);
                yield encode(new Node(order[n-1], left, right));
            }
            default -> encode(root);
        };
    }

    private String treeOperations() {
        int[] keys = distinct(pick(5, 8), 1, 30);
        StringJoiner ops = new StringJoiner(";");
        for (int key : keys) ops.add(line(1, key));
        int victim = keys[random.nextInt(keys.length)];
        ops.add(line(0, victim)).add(line(-1, victim)).add(line(0, victim));
        return ops.toString();
    }

    private String compression() {
        int n = length();
        int[] parent = new int[n];
        for (int i = 1; i < n; i++) parent[i] = i < 4 ? i-1 : pick(0, i);
        return lines(line(parent), line(3, pick(4, n-1), n-1, 3));
    }

    private String graph(String id) {
        boolean traversal = id.equals("dfs") || id.equals("bfs");
        boolean course = id.equals("courses") || id.equals("topological");
        boolean spanning = id.equals("prim") || id.equals("kruskal");
        boolean union = id.equals("union-find");
        boolean signed = id.equals("bellman-ford") || id.equals("floyd");
        boolean shortest = id.equals("dijkstra") || signed;
        int n = pick(4, id.equals("floyd") ? 5 : 6);
        int[] vertex = distinct(n, 0, n-1);
        // Build a small graph in traversal order, then permute its labels. The two
        // branches allow BFS and DFS to diverge. In a shortest-path lesson vertex 1
        // is first reached by a costly edge and later improved through vertex 2.
        int limit = union && n > 4 && random.nextBoolean() ? n-1 : n;
        List<int[]> arcs = new ArrayList<>();
        arcs.add(new int[]{0, 1, pick(7, 10)});
        arcs.add(new int[]{0, 2, pick(1, 3)});
        arcs.add(new int[]{1, 3, pick(1, 6)});
        if (shortest) arcs.add(new int[]{2, 1, signed ? -pick(1, 3) : pick(1, 3)});
        for (int i = 4; i < limit; i++) arcs.add(new int[]{pick(1, i-1), i, pick(1, 8)});
        if (spanning || union || traversal || random.nextBoolean())
            arcs.add(new int[]{2, 3, pick(1, 5)});
        if (spanning || union) arcs.add(new int[]{0, 3, pick(2, 9)});
        if (course && pick(0, 3) == 0) arcs.add(new int[]{3, 0, 0});
        if (signed && pick(0, 4) == 0) arcs.add(new int[]{1, 2, -1});

        StringJoiner edges = new StringJoiner(";");
        for (int[] arc : arcs) {
            int from = vertex[arc[0]], to = vertex[arc[1]];
            if (course) edges.add(line(to, from));
            else if (spanning || shortest) edges.add(line(from, to, arc[2]));
            else edges.add(line(from, to));
        }
        return traversal || id.equals("dijkstra") || id.equals("bellman-ford")
            ? lines(n, vertex[0], edges) : lines(n, edges);
    }

    private String word(String alphabet, int length) {
        StringBuilder out = new StringBuilder(length);
        for (int i = 0; i < length; i++) out.append(alphabet.charAt(random.nextInt(alphabet.length())));
        return out.toString();
    }

    private static String reversed(String word) {
        return new StringBuilder(word).reverse().toString();
    }

    private String brackets(int pairs, boolean mixed) {
        if (pairs == 0) return "";
        int kind = mixed ? random.nextInt(3) : 0;
        int inside = random.nextInt(pairs);
        return "([{".charAt(kind) + brackets(inside, mixed) + ")]}".charAt(kind)
            + brackets(pairs - inside - 1, mixed);
    }

    private String strings(String id) {
        return switch (id) {
            case "unique" -> word("abcde", pick(7, 12));
            case "partition" -> word("ab", pick(2, 5)) + word("cde", pick(3, 6)) + word("fg", 3);
            case "valid-brackets" -> {
                String balanced = brackets(pick(3, 5), true);
                yield random.nextBoolean() ? balanced : balanced + "]";
            }
            case "valid-parens-length" -> word("()", 3) + brackets(pick(1, 3), false) + word("()", 4);
            case "kmp" -> {
                String unit = word("abc", 2);
                String p = unit + unit + "d";
                yield lines(word("abc", 2) + unit + p + word("abc", 2), p);
            }
            case "anagrams", "min-cover" -> {
                String p = word("abcd", pick(2, 4));
                String middle = p.charAt(0) + word("abcde", pick(2, 4)) + p.substring(1);
                yield lines(word("abcde", 2) + middle + reversed(p) + word("abcde", 2), p);
            }
            case "group-anagrams" -> {
                String a = word("abcd", 3), b = word("efgh", 3);
                yield String.join(" ", a, b, reversed(a), word("ijkl", 3), reversed(b), a.substring(1)+a.charAt(0));
            }
            case "decode-string" -> number(2, 3) + "[" + word("abc", 1)
                + number(2, 4) + "[" + word("def", 2) + "]]" + word("abc", 1);
            case "trie" -> {
                String prefix = word("abc", pick(1, 3));
                String a = prefix + word("def", 2), b = prefix + word("ghi", 2);
                yield String.join(" ", "+"+a, "^"+prefix, "?"+prefix, "+"+b, "?"+a, "?"+b,
                    "+"+prefix, "?"+prefix, "^z");
            }
            case "edit", "lcs" -> {
                String shared = word("abc", 2);
                yield lines(word("abcd", 2) + shared + word("abcd", 1),
                    word("abcd", 1) + shared + word("abcd", pick(1, 3)));
            }
            case "longest-palindrome", "palindrome-cut" -> {
                String half = word("abcd", 2);
                String center = random.nextBoolean() ? word("abc", 1) : "";
                yield word("abc", 1) + half + center + reversed(half) + word("abc", 1);
            }
            case "word-break" -> {
                String a = word("abc", 2), b = word("def", pick(2, 3));
                String s = a + b + a + (pick(0, 3) == 0 ? "z" : "");
                yield lines(s, String.join(" ", a.substring(0, 1), a, b, a + b.substring(0, 1)));
            }
            case "word-search" -> {
                String top = word("ABCD", 4), mid = word("ABCD", 4);
                String route = (top + reversed(mid)).substring(1, pick(5, 7));
                if (pick(0, 3) == 0) route = reversed(route);
                yield lines(String.join(" ", top, mid, word("ABCD", 4)), route);
            }
            default -> throw new AssertionError(id);
        };
    }

    private String intervals() {
        int count = pick(4, 6);
        StringJoiner result = new StringJoiner(";");
        for (int i = 0; i < count; i++) {
            int from = pick(0, 12);
            result.add(line(from, from + pick(1, 5)));
        }
        return result.toString();
    }

    private String gas() {
        int n = pick(4, 7);
        int[] gas = values(n, 1, 6), cost = values(n, 1, 6);
        int deficit = Arrays.stream(cost).sum() - Arrays.stream(gas).sum();
        if (deficit > 0 && random.nextBoolean()) gas[random.nextInt(n)] += deficit;
        return lines(line(gas), line(cost));
    }

    private String jumps() {
        int[] a = values(length(), 1, 3);
        if (pick(0, 3) == 0) {
            // A concealed unreachable suffix. Every jump before this hole ends at or before it.
            int stop = pick(2, a.length - 2);
            for (int i = 0; i <= stop; i++) a[i] = Math.min(a[i], stop - i);
        } else {
            a[0] = pick(2, 3); a[1] = 0;
        }
        return line(a);
    }

    private String partition() {
        int[] a = values(pick(4, 6), 1, 6);
        if (random.nextBoolean()) {
            // A known equal partition without fixing either group's position.
            int first = a[0] + a[1];
            int second = Arrays.stream(a, 2, a.length - 1).sum();
            if (first == second) { a[0]++; first++; }
            a[a.length-1] = Math.abs(first - second);
        }
        return line(shuffle(a));
    }

    private String prices(String id) {
        int[] p = values(length(), 1, 12);
        p[0] = pick(1, 4);
        p[1] = pick(6, 11);
        p[2] = pick(1, 5);
        return switch (id) {
            case "stock-k" -> lines(line(p), pick(1, 3));
            case "stock-fee" -> lines(line(p), pick(1, 4));
            default -> line(p);
        };
    }
}
