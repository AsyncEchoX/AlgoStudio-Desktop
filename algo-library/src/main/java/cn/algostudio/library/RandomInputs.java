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
            // CodeTop 101–500. Alternative methods share these generators.
            case "ip-scan" -> number(0,300)+"."+number(0,255)+"."+number(0,255)+"."+number(0,255);
            case "tree-codec-pre" -> tree("invert");
            case "calculator-signs" -> "("+number(0,99)+" - ("+number(0,39)+"+"+number(0,45)+")) + "+number(0,29);
            case "lfu-buckets" -> {
                int[][] q=new int[12][3];
                for(int[] row:q) {
                    row[0]=pick(0, 1);
                    row[1]=pick(0, 4);
                    row[2]=row[0]*pick(1, 20);
                }
                yield lines(pick(1, 3), grid(q));
            }
            case "tree-substructure" -> lines(tree("invert"),number(-6,15));
            case "digits-monostack" -> {
                String x=decimal(9);
                yield lines(x, pick(0, x.length()));
            }
            case "three-closest" -> lines(line(values(pick(3,8),-8,8)),pick(-9,9));
            case "combo-once" -> lines(line(values(pick(3,8),1,8)),pick(2,16));
            case "inversions-merge" -> line(values(length(),-4,7));
            case "list-rotate-ring" -> lines(line(values(length(),0,9)),pick(0,30));
            case "increasing-grid-path" -> {
                int[][] a=new int[pick(2, 4)][pick(2, 5)];
                for(int i=0;i<a.length;i++)a[i]=values(a[i].length, 0, 9);
                yield grid(a);
            }
            case "ct125-two-stack-queue" -> sample("two-stack-queue");
            case "duplicate-signs" -> {
                int n=length();
                int[] a=new int[n];
                for(int i=0;i<n;i++)a[i]=1+i;
                a[n-1]=a[0];
                a[n-2]=a[1];
                yield line(shuffle(a));
            }
            case "diagonal-sums" -> {
                int[][] a=new int[pick(2, 4)][pick(2, 5)];
                for(int i=0;i<a.length;i++)a[i]=values(a[i].length, 0, 9);
                yield grid(a);
            }
            case "odd-even-sorted" -> {
                int n=length();
                int[] a=sorted((n+1)/2, false), b=sorted(n/2, false), v=new int[n];
                for(int i=0;i<n;i++)v[i]=i%2==0?a[i/2]:b[b.length-1-i/2];
                yield line(v);
            }
            case "dependency-kahn" -> {
                int n=pick(3, 8);
                int[][] edges=new int[pick(2, 9)][2];
                for(int[] e:edges) {
                    e[0]=pick(0, n-1);
                    e[1]=pick(0, n-1);
                }
                yield lines(n, grid(edges));
            }
            case "offer-ring-morris" -> {
                int n=length();
                yield encode(shape(sorted(n, true), 0, n));
            }
            case "complete-gap" -> {
                int n=length();
                if(random.nextBoolean())yield line(values(n, -9, 9));
                yield tree("invert");
            }
            case "candy-slopes" -> line(values(length(),0,5));
            case "reverse-integer-check" -> number(-2000000000,2000000000);
            case "ascii-palindrome" -> {
                String a=word("ab01C,.", pick(3, 7));
                yield random.nextBoolean()?a+"!"+reversed(a):a;
            }
            case "subtree-kmp" -> {
                int n=length();
                Node a=shape(values(n, -2, 3), 0, n);
                yield lines(encode(a), random.nextBoolean()?encode(a.left):"99");
            }
            case "decode-rolling" -> word("00112234567",length());
            case "pow-binary" -> {
                double x=pick(-6, 6)/2.0;
                yield lines(x, x==0?pick(1, 8):pick(-8, 9));
            }
            case "lexicographic-level" -> {
                int n=pick(10, 1024);
                yield lines(n, pick(1, n));
            }
            case "spiral-generate" -> number(1,6);
            case "sum-forward-carry" -> {
                int[] a=values(length(), 0, 9), b=values(pick(1, 8), 0, 9);
                a[0]=pick(1, 9);
                b[0]=pick(1, 9);
                yield lines(line(a), line(b));
            }
            case "regex-row" -> {
                StringBuilder a=new StringBuilder();
                for(int i=0, n=pick(2, 6);i<n;i++) {
                    a.append(word("abc.", 1));
                    if(random.nextBoolean())a.append("*");
                }
                yield lines(word("abc", pick(2, 7)), a);
            }
            case "offer-least-partition" -> {
                int n=length();
                yield lines(line(values(n, -6, 10)), pick(0, n));
            }
            case "bst-delete-iter" -> {
                int n=length();
                int[] a=sorted(n, true);
                yield lines(encode(shape(a, 0, n)), a[pick(0, n-1)]);
            }
            case "bst-kth-reverse" -> tree("kth-bst");
            case "ct155-max-subarray" -> sample("max-subarray");
            case "wild-brackets-range" -> word("()**",length());
            case "fib-mod-doubling" -> number(2,42);
            case "pal-subsequence-row" -> word("abcde",length());
            case "frog-mod-doubling" -> number(2,42);
            case "queue-as-stack-rotate" -> {
                int a=pick(-9, 9), b=pick(-9, 9);
                yield "empty push "+a+" push "+b+" top pop push "+pick(1, 8)+" top pop pop empty";
            }
            case "triangle-inplace" -> {
                int[][] a=new int[pick(2, 6)][];
                for(int i=0;i<a.length;i++)a[i]=values(i+1, -3, 9);
                yield grid(a);
            }
            case "list-odd-even" -> line(values(length(),0,9));
            case "cycle-return-ways" -> number(2,13);
            case "ct165-search-matrix-ii" -> sample("search-matrix-ii");
            case "interleave-row" -> {
                String x=word("abc", 4), y=word("abc", 4);
                int k=pick(0, 4);
                yield lines(x, y, x.substring(0, k)+y+x.substring(k)+(random.nextBoolean()?"":"z"));
            }
            case "tree-in-post-stack" -> {
                int n=length();
                int[] a=distinct(n, -7, 15);
                Node root=shape(a, 0, n);
                StringJoiner out=new StringJoiner(" ");
                postorder(root, out);
                yield lines(line(a), out);
            }
            case "shuffle-fisher-yates" -> {
                int n=length();
                int[] picks=new int[n];
                for(int i=0;i<n;i++)picks[i]=pick(0, i);
                yield lines(line(distinct(n, -9, 19)), line(picks));
            }
            case "pal-number-half" -> {
                int x=pick(10, 99);
                yield random.nextBoolean()?Integer.toString(x)+reversed(Integer.toString(x)):number(-1000, 10000);
            }
            case "glob-backtrack" -> lines(word("abc",pick(2,8)),word("abc?**",pick(2,7)));
            case "bst-count-catalan" -> number(2,12);
            case "josephus-remap" -> lines(pick(3,13),pick(1,17));
            case "max-rect-stack" -> {
                StringJoiner sj=new StringJoiner(" ");
                int m=pick(2, 5), n=pick(3, 6);
                for(int i=0;i<m;i++)sj.add(word("011", n));
                yield sj.toString();
            }
            case "make24-groups" -> line(values(4,1,9));
            case "triangle-count-ends" -> line(values(length(),0,9));
            case "egg-binomial" -> lines(pick(1,6),pick(3,60));
            case "odds-partition" -> line(values(length(),-9,9));
            case "flip-ones-window" -> {
                int n=length();
                yield lines(line(values(n, 0, 1)), pick(0, 3));
            }
            case "nth-digit-block" -> number(1,2000);
            case "dedup-letters-stack" -> word("abcde",pick(5,12));
            case "repeat-atleast-window" -> lines(word("abcd",pick(6,14)),pick(1,4));
            case "meeting-scan" -> intervals();
            case "obstacle-paths-row" -> {
                int[][] a=new int[pick(2, 5)][pick(2, 5)];
                for(int[] row:a)for(int j=0;j<row.length;j++)row[j]=pick(0, 3)==0?1:0;
                a[0][0]=a[a.length-1][a[0].length-1]=0;
                yield grid(a);
            }
            case "lis-count-bit" -> line(values(length(),-3,6));
            case "matrix-kth-value" -> {
                int n=pick(2, 5);
                int[][] a=new int[n][n];
                for(int i=0;i<n;i++)for(int j=0;j<n;j++)a[i][j]=Math.max(i>0?a[i-1][j]:-10, j>0?a[i][j-1]:-10)+pick(0, 5);
                yield lines(grid(a), pick(1, n*n));
            }
            case "words-top-heap" -> {
                StringJoiner words=new StringJoiner(" ");
                String[] a={"egg", "cat", "tea", "bat", "book"};
                for(String w:a)words.add(w);
                for(int i=0;i<9;i++)words.add(a[pick(0, 4)]);
                yield lines(words, pick(1, 5));
            }
            case "reverse-chars-ends" -> word("abCD3!",length());
            case "signed-sum-knapsack" -> {
                int[] a=values(length(), 0, 5);
                int sum=0;
                for(int v:a)sum+=random.nextBoolean()?v:-v;
                yield lines(line(a), sum);
            }
            case "ugly-three" -> number(3,24);
            case "base36-carry" -> lines(word("0123456789abcdefghijklmnopqrstuvwxyz",length()),word("12389wxyz",pick(2,7)));
            case "ct198-spiral-matrix" -> sample("spiral-matrix");
            case "ct199-invert" -> sample("invert");
            case "weighted-prefix" -> {
                int[] a=values(pick(2, 6), 1, 8);
                yield lines(line(a), line(values(8, 1, Arrays.stream(a).sum())));
            }
            case "duplicate-suffix-automaton" -> {
                String x=word("abc", pick(3, 6));
                yield x+word("def", pick(1, 3))+x;
            }
            case "roman-greedy" -> number(1,3999);
            case "pal-count-manacher" -> word("aabc",length());
            case "unix-path-stack" -> {
                String[] parts={"a", "b", "code", ".", "..", "...", ""};
                StringJoiner sj=new StringJoiner("/", "/", "/");
                for(int i=0, n=length();i<n;i++)sj.add(parts[pick(0, parts.length-1)]);
                yield sj.toString();
            }
            case "max-swap-suffix" -> number(0,9999999);
            case "ct207-add-lists" -> sample("add-lists");
            case "arrays-intersection-set" -> lines(line(values(length(),-3,6)),line(values(length(),-3,6)));
            case "ct209-majority-element" -> sample("majority-element");
            case "chinese-number-groups" -> {
                long n=(long)pick(1, 9999)*100000000L+pick(0, 5000)*10000L+pick(0, 9999);
                yield Long.toString(random.nextBoolean()?n:-n);
            }
            case "four-sum-pointers" -> lines(line(values(length(),-5,5)),pick(-4,5));
            case "break-threes" -> number(2,23);
            case "min-depth-bfs" -> tree("invert");
            case "compress-run-place" -> {
                StringBuilder a=new StringBuilder();
                for(int i=0, n=pick(2, 5);i<n;i++)a.append(word("abc", 1).repeat(pick(1, 8)));
                yield a.toString();
            }
            case "next-ring-stack" -> line(values(length(),-5,10));
            case "smallest-k-partition" -> {
                int n=length();
                yield lines(line(values(n, -6, 10)), pick(0, n));
            }
            case "partition-list-tails" -> lines(line(values(length(),0,9)),pick(2,7));
            case "straight-range" -> {
                int[] a=values(5, 1, 13);
                if(random.nextBoolean()) {
                    int x=pick(1, 9);
                    for(int i=0;i<5;i++)a[i]=x+i;
                }
                for(int i=0, n=pick(0, 2);i<n;i++)a[i]=0;
                yield line(shuffle(a));
            }
            case "ct220-intersection" -> sample("intersection");
            case "dedupe-twice" -> line(sorted(length(),false));
            case "distinct-subseq-row" -> {
                String a=word("abc", length());
                yield lines(a, ""+a.charAt(0)+a.charAt(2)+a.charAt(5));
            }
            case "first-dup-in-array" -> {
                int n=length();
                int[] a=values(n, 0, n-1);
                a[n-1]=a[0];
                yield line(a);
            }
            case "random-set-dense" -> {
                int[] x=distinct(4, -9, 20);
                yield "insert "+x[0]+" insert "+x[1]+" insert "+x[2]+" getRandom "+pick(0, 2)+" remove "+x[1]+" insert "+x[0]+" getRandom "+pick(0, 1)+" remove "+x[3];
            }
            case "pizza-fast" -> {
                StringJoiner sj=new StringJoiner(" ");
                int n=pick(2, 5), m=pick(2, 5);
                for(int i=0;i<m;i++)sj.add(word("A..A", n));
                yield lines(sj, pick(1, 4));
            }
            case "repeat-pattern-kmp" -> {
                String a=word("abc", pick(1, 4));
                yield a.repeat(pick(2, 4))+(random.nextBoolean()?"":"z");
            }
            case "sheet-column" -> number(1,50000);
            case "adjacent-cancel" -> word("aabbcc",pick(5,16));
            case "rotated-min-ii" -> {
                int n=length();
                int[] a=sorted(n, false), b=new int[n];
                int offset=pick(0, n-1);
                for(int i=0;i<n;i++)b[i]=a[(i+offset)%n];
                yield line(b);
            }
            case "sum-div3-remove" -> line(values(length(),1,12));
            case "at-most-digits" -> {
                int[] a=distinct(pick(2, 5), 1, 9);
                Arrays.sort(a);
                yield lines(line(a), pick(10, 2000));
            }
            case "max-submatrix-kadane" -> {
                int[][] a=new int[pick(2, 5)][pick(2, 6)];
                for(int i=0;i<a.length;i++)a[i]=values(a[i].length, -7, 7);
                yield grid(a);
            }
            case "two-single-xor" -> {
                int n=pick(2, 6);
                int[] a=distinct(n+2, -20, 20), v=Arrays.copyOf(a, 2*n+2);
                for(int i=0;i<n;i++)v[n+2+i]=a[i];
                yield line(shuffle(v));
            }
            case "hamming-clear" -> number(0,65535);
            case "rob-tree-pair" -> {
                int n=length();
                yield encode(shape(values(n, 0, 10), 0, n));
            }
            case "min-concat-merge" -> line(values(length(),0,132));
            case "zigzag-period" -> lines(word("CODEALGM",pick(7,15)),pick(2,5));
            case "ct239-path-sum-list" -> sample("path-sum-list");
            case "sudoku-mrv" -> {
                int shift=pick(0, 8);
                int[] a=shuffle(new int[]{1, 2, 3, 4, 5, 6, 7, 8, 9});
                StringJoiner out=new StringJoiner(" ");
                for(int r=0;r<9;r++) {
                    StringBuilder row=new StringBuilder();
                    for(int c=0;c<9;c++) {
                        int x=(3*r+r/3+c)%9;
                        row.append((c+r+shift)%9==0||((r+shift)%3==0&&c==(shift+2)%9)?'.':(char)(48+a[x]));
                    }
                    out.add(row);
                }
                yield out.toString();
            }
            case "permutation-missing" -> {
                String a=word("abc", 3);
                yield lines(a, word("abcd", 3)+(random.nextBoolean()?reversed(a):word("abcd", 3))+word("abcd", 3));
            }
            case "next-number-pivot" -> number(10,9999999);
            case "shortest-k-deque" -> lines(line(values(length(),-5,8)),pick(4,15));
            case "sorted-count-bounds" -> {
                int[] a=sorted(length(), false);
                yield lines(line(a), a[pick(0, a.length-1)]);
            }
            case "split-max-binary" -> {
                int n=length();
                yield lines(line(values(n, 0, 12)), pick(1, n));
            }
            case "balanced-prefix-first" -> line(values(length(),0,1));
            case "ip-byte-shifts" -> {
                String ip=pick(0, 255)+"."+pick(0, 255)+"."+pick(0, 255)+"."+pick(0, 255);
                yield lines(ip, random.nextLong(4294967296L));
            }
            case "anagram-freq" -> {
                String a=word("abcd", length());
                yield lines(a, random.nextBoolean()?reversed(a):word("abcde", a.length()));
            }
            case "ring-queue-count" -> {
                int a=pick(1, 20), b=pick(1, 20);
                yield lines(pick(1, 3), "isEmpty enQueue "+a+" enQueue "+b+" isFull Front deQueue enQueue "+pick(0, 9)+" Rear isFull");
            }
            case "ct251-unique" -> sample("unique");
            case "remove-brackets-dfs" -> word("(()))ab",pick(5,9));
            case "bst-ring-morris" -> {
                int n=length();
                yield encode(shape(sorted(n, true), 0, n));
            }
            case "count-complete-search" -> line(values(pick(3,15),0,20));
            case "offer-rotated-min" -> {
                int n=length();
                int[] a=sorted(n, false), b=new int[n];
                int offset=pick(0, n-1);
                for(int i=0;i<n;i++)b[i]=a[(i+offset)%n];
                yield line(b);
            }
            case "root-leaf-paths" -> tree("invert");
            case "surrounded-bfs" -> {
                StringJoiner a=new StringJoiner(" ");
                int n=pick(3, 6), m=pick(3, 6);
                for(int i=0;i<m;i++)a.add(word("XOX", n));
                yield a.toString();
            }
            case "postorder-check-stack" -> {
                int n=length();
                int[] a=sorted(n, true);
                if(random.nextBoolean())yield line(shuffle(a));
                StringJoiner out=new StringJoiner(" ");
                postorder(shape(a, 0, n), out);
                yield out.toString();
            }
            case "tree-distance-parents" -> {
                int n=length();
                int[] a=distinct(n, -5, 16);
                yield lines(encode(shape(a, 0, n)), a[pick(0, n-1)], pick(0, 4));
            }
            case "lcis-start" -> line(values(length(),-6,8));
            case "two-sorted-ends" -> {
                int n=length();
                int[] a=sorted(n, true);
                int start=random.nextBoolean()?0:n-2;
                yield lines(line(a), a[start]+a[start+1]);
            }
            case "same-tree-recursive" -> {
                String a=tree("invert");
                yield lines(a, random.nextBoolean()?a:tree("invert"));
            }
            case "words-reverse-ends" -> word("abcdef",pick(2,7))+" "+word("abc",pick(1,6))+" "+word("dfg",pick(2,5));
            case "levels-up-queue" -> tree("invert");
            case "postfix-stack-eval" -> {
                int a=pick(-9, 9), b=pick(1, 8), c=pick(2, 6);
                yield a+" "+b+" + "+c+" * "+pick(1, 7)+" /";
            }
            case "bst-lca-split" -> {
                int n=length();
                int[] a=sorted(n, true);
                int[] idx=distinct(2, 0, n-1);
                yield lines(encode(shape(a, 0, n)), a[idx[0]], a[idx[1]]);
            }
            case "square-ends" -> line(sorted(length(),false));
            case "missing-number-xor" -> {
                int n=length();
                yield line(distinct(n, 0, n));
            }
            case "additive-string" -> {
                int a=pick(0, 20), b=pick(0, 30);
                yield ""+a+b+(a+b)+(a+2*b)+(random.nextBoolean()?"":"7");
            }
            case "envelope-lis" -> {
                int[][] a=new int[length()][2];
                for(int[] e:a) {
                    e[0]=pick(1, 8);
                    e[1]=pick(1, 9);
                }
                yield grid(a);
            }
            case "digit-one-cycles" -> number(0,6000);
            case "stack-sequence-inplace" -> {
                int[] a=distinct(length(), -8, 14);
                int[] b=a.clone();
                if(random.nextBoolean())shuffle(b);
                else {
                    for(int l=0, r=b.length-1;l<r;l++, r--) {
                        int x=b[l];
                        b[l]=b[r];
                        b[r]=x;
                    }
                }
                yield lines(line(a), line(b));
            }
            case "lexical-next" -> number(10,42);
            case "multiple-prefix-first" -> lines(line(values(length(),0,9)),pick(2,15));
            case "single-pairs-binary" -> {
                int[] a=sorted(pick(3, 7), true), b=new int[a.length*2-1];
                int single=pick(0, a.length-1), j=0;
                for(int i=0;i<a.length;i++) {
                    b[j++]=a[i];
                    if(i!=single)b[j++]=a[i];
                }
                yield line(b);
            }
            case "hashmap-chain" -> {
                int k=pick(1, 16);
                yield grid(new int[][]{{1, k, pick(1, 9)}, {1, k+17, pick(1, 9)}, {0, k, 0}, {1, k, pick(11, 20)}, {0, k, 0}, {2, k, 0}, {0, k, 0}, {0, k+17, 0}});
            }
            case "primes-euler" -> number(10,52);
            case "roman-read-back" -> {
                String[] a={"", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX"}, b={"X", "XX", "XXX", "XL", "L", "LX", "LXX", "LXXX", "XC"};
                yield "M".repeat(pick(0, 3))+b[pick(0, 8)]+a[pick(0, 9)];
            }
            case "ct287-zigzag-level" -> sample("zigzag-level");
            case "middle-fast-slow" -> line(values(length(),0,9));
            case "brick-boundary-count" -> {
                StringJoiner wall=new StringJoiner(";");
                for(int i=0, m=pick(3, 7);i<m;i++) {
                    int w=8;
                    StringJoiner row=new StringJoiner(" ");
                    while(w>0) {
                        int piece=pick(1, Math.min(w, 4));
                        row.add(Integer.toString(piece));
                        w-=piece;
                    }
                    wall.add(row.toString());
                }
                yield wall.toString();
            }
            case "array-order-heap" -> line(values(length(),-10,10));
            case "divisible-prefix-count" -> lines(line(values(length(),-6,6)),pick(1,8));
            case "compress-shorter" -> {
                StringBuilder out=new StringBuilder();
                for(int i=0, n=pick(2, 6);i<n;i++)out.append(word("aAbBC", 1).repeat(pick(1, 8)));
                yield out.toString();
            }
            case "distinct-window-count" -> lines(word("算法学习abc",length()),pick(1,4));
            case "near-palindrome-ends" -> {
                String a=word("abc", pick(2, 6));
                yield random.nextBoolean()?a+"x"+reversed(a):word("abcd", length());
            }
            case "list-to-bst-inorder" -> line(sorted(length(),true));
            case "tree-merge-dfs" -> lines(tree("invert"),tree("invert"));
            case "ct298-reverse" -> sample("reverse");
            case "hanoi-recursive" -> {
                int n=pick(2, 5);
                int[] a=new int[n];
                for(int i=0;i<n;i++)a[i]=n-1-i;
                yield line(a);
            }
            case "rotated-first-search" -> {
                int n=length();
                int[] a=sorted(n, false), b=new int[n];
                int offset=pick(0, n-1);
                for(int i=0;i<n;i++)b[i]=a[(i+offset)%n];
                yield lines(line(b), random.nextBoolean()?a[pick(0, n-1)]:30);
            }
            case "mountain-sides" -> {
                int n=length();
                int[] a=new int[n];
                int peak=pick(1, n-2);
                for(int i=0;i<n;i++)a[i]=20-Math.abs(i-peak)*(i<=peak?1:2);
                yield lines(line(a), random.nextBoolean()?a[pick(0, n-1)]:21);
            }
            case "ct302-copy-interleaved" -> sample("random-copy");
            case "equal-k-mask" -> {
                int n=pick(4, 8);
                yield lines(line(values(n, 1, 7)), pick(2, 4));
            }
            case "divide-binary" -> lines(pick(-100000,100000),random.nextBoolean()?pick(1,100):pick(-100,-1));
            case "triple-extrema" -> line(values(length(),-10,10));
            case "justify-division" -> {
                int w=pick(5, 11);
                StringJoiner out=new StringJoiner(" ");
                for(int i=0, n=length();i<n;i++)out.add(word("abct", pick(1, 5)));
                yield lines(out, w);
            }
            case "fraction-remainders" -> lines(pick(-150,200),pick(1,50));
            case "asteroid-stack" -> {
                int[] a=values(length(), 1, 10);
                for(int i=0;i<a.length;i++)if(random.nextBoolean())a[i]=-a[i];
                yield line(a);
            }
            case "maximum-gap-bins" -> line(values(length(),0,90));
            case "permutation-rank-bit" -> {
                int n=pick(2, 8), f=1;
                for(int i=2;i<=n;i++)f*=i;
                yield lines(n, pick(1, f));
            }
            case "burst-interval" -> line(values(pick(3,7),0,9));
            case "triplet-tails" -> line(values(length(),-4,7));
            case "thousands-forward" -> number(0,2000000000);
            case "trailing-fives" -> number(0,1000000000);
            case "lock-meet" -> {
                StringJoiner dead=new StringJoiner(" ");
                for(int i=0;i<4;i++)dead.add(word("12345678", 4));
                yield lines(dead, word("0019", 4));
            }
            case "province-bfs" -> {
                int n=pick(3, 7);
                int[][] a=new int[n][n];
                for(int i=0;i<n;i++) {
                    a[i][i]=1;
                    for(int j=0;j<i;j++)a[i][j]=a[j][i]=pick(0, 2)==0?1:0;
                }
                yield grid(a);
            }
            case "ct318-stack-sequence-inplace" -> sample("stack-sequence-inplace");
            case "ct319-build-tree-stack" -> sample("build-tree");
            case "first-unique-count" -> word("abcd",length());
            case "balloons-right" -> {
                int[][] a=new int[length()][2];
                for(int[] row:a) {
                    row[0]=pick(-6, 10);
                    row[1]=row[0]+pick(1, 6);
                }
                yield grid(a);
            }
            case "ct322-lru" -> sample("lru");
            case "ladder-mutate" -> {
                String prefix=word("ab", 2);
                yield lines(prefix+"aa", prefix+"bb", prefix+"ba "+prefix+"ca "+(random.nextBoolean()?prefix+"bb":prefix+"dc"));
            }
            case "unsorted-two-sweeps" -> line(values(length(),0,9));
            case "recover-bst-morris" -> {
                int n=length();
                int[] a=sorted(n, true);
                int i=pick(0, n-2), j=pick(i+1, n-1), temp=a[i];
                a[i]=a[j];
                a[j]=temp;
                yield encode(shape(a, 0, n));
            }
            case "singleton-fsm" -> {
                int[] x=distinct(pick(2, 6), -30, 30);
                int[] a=new int[3*x.length-2];
                for(int i=0;i<a.length;i++)a[i]=x[i/3];
                yield line(shuffle(a));
            }
            case "mountain-length-run" -> line(values(length(),0,10));
            case "compound-expression-stack" -> {
                int a=pick(0, 9), b=pick(1, 9), c=pick(1, 7);
                yield "("+a+"-"+b+")*"+c+"+("+b+"+"+a+")/"+pick(1, 9);
            }
            case "rect-intersect" -> {
                int x=pick(-4, 5), y=pick(-4, 5);
                yield lines(line(0, 0, 4, 4), line(x, y, x+pick(1, 6), y+pick(1, 6)));
            }
            case "winner-rolling" -> line(values(length(),0,30));
            case "closest-window" -> {
                int n=length();
                yield lines(line(sorted(n, false)), pick(1, n), pick(-9, 19));
            }
            case "happy-floyd" -> number(1,10000);
            case "smaller-bit" -> line(values(length(),-6,8));
            case "insert-palindrome-rolling" -> word("abcd",length());
            case "rain-grid-heap" -> {
                int[][] a=new int[pick(3, 6)][pick(3, 6)];
                for(int i=0;i<a.length;i++)a[i]=values(a[i].length, 0, 9);
                yield grid(a);
            }
            case "subtract-borrow" -> lines(decimal(7),decimal(7));
            case "letter-orders-next" -> word("abcd",pick(2,5));
            case "translate-rolling" -> number(0,1000000);
            case "ct339-nqueens-bits" -> number(1,6);
            case "column-horner" -> word("ABCDEFGHIJKLMNOPQRSTUVWXYZ",pick(1,5));
            case "ct341-rotate-image" -> sample("rotate-image");
            case "connect-level-tail" -> tree("invert");
            case "skiplist-layers" -> {
                int a=pick(1, 6), b=pick(7, 12);
                int[] h={1, 1, 1};
                for(int i=0;i<3;i++)while(h[i]<6&&random.nextBoolean())h[i]++;
                yield "add "+a+" "+h[0]+" add "+b+" "+h[1]+" search "+a+" add "+a+" "+h[2]+" erase "+a+" search "+a+" erase "+b+" search "+b;
            }
            case "clone-graph-depth" -> {
                int n=pick(2, 8);
                StringJoiner edges=new StringJoiner(";");
                for(int i=2;i<=n;i++)edges.add(line(pick(1, i-1), i));
                yield lines(n, edges);
            }
            case "interval-meet" -> {
                StringJoiner a=new StringJoiner(";"), b=new StringJoiner(";");
                for(int i=0;i<4;i++) {
                    a.add(line(5*i, 5*i+pick(1, 4)));
                    b.add(line(5*i+pick(0, 2), 5*i+3));
                }
                yield lines(a, b);
            }
            case "consecutive-series" -> number(3,160);
            case "evens-inplace" -> line(values(length(),0,18));
            case "valid-board-mask" -> {
                char[][] a=new char[9][9];
                for(char[] row:a)Arrays.fill(row, '.');
                for(int i=0;i<9;i++)a[i][pick(0, 8)]=(char)(49+pick(0, 8));
                StringJoiner result=new StringJoiner(" ");
                for(char[] row:a)result.add(new String(row));
                yield result.toString();
            }
            case "pattern-middle-stack" -> line(values(length(),-8,10));
            case "minima-contribution" -> line(values(length(),1,20));
            case "collinear-normal" -> {
                int n=length();
                int[][] a=new int[n][2];
                for(int j=0;j<n;j++) {
                    a[j][0]=j;
                    a[j][1]=pick(-3, 3);
                }
                yield grid(a);
            }
            case "nary-bfs" -> {
                int[] x=values(length(), -12, 30);
                StringJoiner out=new StringJoiner(" ");
                out.add(Integer.toString(x[0]));
                int i=1;
                while(i<x.length) {
                    out.add("null");
                    int take=pick(1, Math.min(4, x.length-i));
                    for(int j=0;j<take;j++)out.add(Integer.toString(x[i++]));
                }
                yield out.toString();
            }
            case "prepost-stack" -> {
                int n=length();
                Node tree=shape(distinct(n, -8, 23), 0, n);
                StringJoiner a=new StringJoiner(" "), b=new StringJoiner(" ");
                preorder(tree, a);
                postorder(tree, b);
                yield lines(a, b);
            }
            case "concat-word-shifts" -> {
                String a=word("ab", 2), b=word("ab", 2);
                yield lines(word("ab", 3)+a+b+a+word("ab", 2), a+" "+b);
            }
            case "break-sentences-dag" -> {
                String x=word("ab", pick(4, 7));
                yield lines(x, "a b ab aa ba");
            }
            case "submat-count-bands" -> {
                int[][] a=new int[pick(2, 5)][pick(2, 5)];
                for(int i=0;i<a.length;i++)a[i]=values(a[i].length, -2, 3);
                yield lines(grid(a), pick(-3, 6));
            }
            case "reorganize-parity" -> word("abc",pick(4,14));
            case "dice-window-count" -> number(1,7);
            case "meetings-adjacent" -> intervals();
            case "banana-speed-search" -> {
                int n=length();
                yield lines(line(values(n, 1, 70)), pick(n, n*5));
            }
            case "insert-segment-bounds" -> {
                int[] x=sorted(length()*2, true);
                int[][] a=new int[x.length/2][2];
                for(int i=0;i<a.length;i++)a[i]=new int[]{x[i*2], x[i*2+1]};
                int b=pick(x[0]-3, x[x.length-1]);
                yield lines(grid(a), line(b, b+pick(0, 9)));
            }
            case "subsequence-forward" -> lines(word("abc",pick(2,5)),word("abc",pick(5,11)));
            case "palindrome-letter-pairs" -> word("AaBbCcd",pick(5,18));
            case "frequency-bucket" -> word("ABCabc012",pick(6,22));
            case "ct367-digit-one-cycles" -> sample("digit-one-cycles");
            case "union-area-intersection" -> {
                int x=pick(-4, 5), y=pick(-4, 5);
                yield lines(line(0, 0, 4, 4), line(x, y, x+pick(1, 6), y+pick(1, 6)));
            }
            case "binary-add-carry" -> lines("1"+word("01",pick(2,12)),"1"+word("01",pick(1,8)));
            case "ct370-word-search" -> sample("word-search");
            case "ct371-break-threes" -> sample("break-threes");
            case "hex-nibbles" -> number(-999999,999999);
            case "small-sum-merge" -> line(values(length(),-3,8));
            case "bst-difference-stack" -> {
                int n=length();
                yield encode(shape(sorted(n, true), 0, n));
            }
            case "atom-suffix-scale" -> "K"+pick(2,6)+"(ON(SO"+pick(2,5)+")"+pick(2,4)+")"+pick(2,5);
            case "power-two-low-bit" -> random.nextBoolean() ? Integer.toString(1<<pick(0,28)) : number(-4,93);
            case "english-number-groups" -> number(0,2000000000);
            case "max-digits-stack" -> {
                int m=pick(3, 6), n=pick(3, 6);
                yield lines(line(values(m, 0, 9)), line(values(n, 0, 9)), pick(2, m+n));
            }
            case "random-multi-index" -> {
                int[] a=distinct(3, -8, 8);
                yield "insert "+a[0]+" insert "+a[1]+" insert "+a[1]+" insert "+a[2]+" getRandom "+pick(0, 3)+" remove "+a[0]+" remove "+a[1]+" getRandom "+pick(0, 1);
            }
            case "parse-chinese-sections" -> {
                String d="一二三四五六七八九";
                yield (random.nextBoolean()?"负":"")+d.charAt(pick(0, 8))+"亿零"+d.charAt(pick(0, 8))+"万"+d.charAt(pick(0, 8))+"千零"+d.charAt(pick(0, 8));
            }
            case "comments-lines" -> {
                String v=word("xyz", 2);
                yield lines(4, "int "+v+";", "a/*"+word("abc", 4), "// ignored",  "*/"+v+";//note");
            }
            case "freq-stack-levels" -> {
                int[] a=distinct(3, -5, 8);
                yield "push "+a[0]+" push "+a[1]+" push "+a[0]+" push "+a[1]+" pop push "+a[2]+" pop pop";
            }
            case "mountain-peak-bisect" -> {
                int n=length(),  peak=pick(1, n-2);
                int[] a=new int[n];
                a[peak]=pick(8, 30);
                for(int i=peak-1;i>=0;i--)a[i]=a[i+1]-pick(1, 4);
                for(int i=peak+1;i<n;i++)a[i]=a[i-1]-pick(1, 5);
                yield line(a);
            }
            case "kth-sorted-partition" -> {
                int m=pick(2, 7), n=pick(2, 8);
                yield lines(line(sorted(m, false)), line(sorted(n, false)), pick(1, m+n));
            }
            case "grid-break-best" -> {
                int m=pick(3, 5), n=pick(3, 5);
                int[][] a=new int[m][n];
                for(int i=0;i<m;i++)a[i]=values(n, 0, 1);
                a[0][0]=a[m-1][n-1]=0;
                yield lines(grid(a), pick(0, 2));
            }
            case "list-zero-prefix" -> {
                int[] a=values(length(), -4, 4);
                a[3]=-a[2];
                yield line(a);
            }
            case "two-symbol-runs" -> word("你好abc",pick(5,17));
            case "add-bits-lookahead" -> lines(pick(-95,199),pick(-62,108));
            case "bst-insert-iterative" -> {
                int n=length();
                int[] a=sorted(n+1, true);
                int i=pick(0, n), x=a[i];
                System.arraycopy(a, i+1, a, i, n-i);
                yield lines(encode(shape(a, 0, n)), x);
            }
            case "replace-window-history" -> lines(word("ABCD",pick(6,16)),pick(0,4));
            case "pairs-k-merge" -> {
                int m=pick(2, 7), n=pick(2, 7);
                yield lines(line(sorted(m, false)), line(sorted(n, false)), pick(1, Math.min(10, m*n)));
            }
            case "rabbit-group-capacity" -> line(values(length(),0,4));
            case "reduce-ends-window" -> {
                int[] a=values(length(), 1, 10);
                int x=random.nextBoolean()?a[0]+a[a.length-1]:pick(1, 40);
                yield lines(line(a), x);
            }
            case "three-equal-cuts" -> {
                int a=pick(-6, 9), b=pick(-4, 5), c=pick(-2, 8);
                yield line(a, b, c, a+b-c, a+b+pick(0, 1));
            }
            case "median-window-lazy" -> {
                int n=pick(7, 15);
                yield lines(line(values(n, -5, 6)), pick(1, n));
            }
            case "snapshot-history" -> {
                int n=pick(2, 8), i=pick(0, n-1);
                yield lines(n, "set "+i+" "+pick(-9, 9)+" snap set "+i+" "+pick(10, 20)+" snap get "+i+" 0 get "+i+" 1 get "+((i+1)%n)+" 1");
            }
            case "max-stack-linked-heap" -> {
                int x=pick(6, 18);
                yield "push "+x+" push "+pick(-9, 3)+" push "+x+" popMax top peekMax popMax pop";
            }
            case "four-pair-count" -> {
                int n=pick(2, 5);
                yield lines(line(values(n, -3, 4)), line(values(n, -4, 3)), line(values(n, -2, 6)), line(values(n, -5, 1)));
            }
            case "circular-subarray-kadane" -> line(values(length(),-7,9));
            case "search-insert-bound" -> {
                int[] a=sorted(length(), true);
                yield lines(line(a), random.nextBoolean()?a[pick(0, a.length-1)]:pick(a[0]-3, a[a.length-1]+3));
            }
            case "cube-root-newton" -> String.format(java.util.Locale.ROOT,"%.3f",pick(-100000,100000)/1000.0);
            case "palindrome-prepend-kmp" -> word("abc",pick(4,15));
            case "nary-depth-recursive" -> {
                int[] x=values(length(), -12, 30);
                StringJoiner out=new StringJoiner(" ");
                out.add(Integer.toString(x[0]));
                int i=1;
                while(i<x.length) {
                    out.add("null");
                    int take=pick(1, Math.min(4, x.length-i));
                    for(int j=0;j<take;j++)out.add(Integer.toString(x[i++]));
                }
                yield out.toString();
            }
            case "bst-iterator-lazy" -> {
                int n=length();
                yield lines(encode(shape(sorted(n, true), 0, n)), ("hasNext next ").repeat(n)+"hasNext");
            }
            case "two-stacks-insertion" -> line(values(length(),-9,9));
            case "ct406-window-max" -> sample("window-max");
            case "square-six-distances" -> {
                int x=pick(-8, 7), y=pick(-4, 6), u=pick(1, 4), v=pick(0, 4);
                yield grid(new int[][]{{x, y}, {x+u, y+v}, {x-v, y+u}, {x+u-v, y+u+v+pick(0, 1)}});
            }
            case "longest-sum-earliest" -> lines(line(values(length(),-5,5)),pick(-6,6));
            case "ship-days-binary" -> {
                int n=length();
                yield lines(line(values(n, 1, 16)), pick(1, n));
            }
            case "stone-balance-bits" -> line(values(length(),1,14));
            case "uncovered-farthest" -> {
                int n=length();
                int[] a=distinct(n, -5, 9);
                int[][] b=new int[n][2];
                for(int i=0;i<n;i++)b[i]=new int[]{a[i], a[i]+pick(1, 12)};
                yield grid(b);
            }
            case "delete-linked-copy" -> {
                int[] a=distinct(length(), -15, 20);
                yield lines(line(a), a[pick(0, a.length-2)]);
            }
            case "min-difference-neighbors" -> lines(line(values(length(),-20,10)),line(values(length(),-6,18)));
            case "arithmetic-seq-last" -> line(values(length(),-6,10));
            case "print-number-range" -> number(1,3);
            case "max-xor-prefixes" -> line(values(length(),0,127));
            case "wood-cut-binary" -> lines(line(values(length(),1,80)),pick(2,16));
            case "folder-trie-parts" -> {
                String x=word("abc", 3);
                yield "/"+x+"/a /def/ghi /"+x+" /"+x+"z /def";
            }
            case "kth-end-value-gap" -> {
                int n=length();
                yield lines(line(values(n, -9, 9)), pick(1, n));
            }
            case "exams-aggregate" -> {
                int[] ids=distinct(3, 1, 18);
                yield lines(line(ids), "Amy Bob Lee", "Math English CS", ids[0]+" Math "+ids[1]+" CS "+ids[0]+" Math "+ids[0]+" English "+ids[pick(0, 2)]+" CS");
            }
            case "intersection-multi-count" -> lines(line(values(length(),-2,5)),line(values(length(),-3,6)));
            case "pascal-row-combinations" -> number(0,12);
            case "min-product-stack" -> line(values(length(),0,12));
            case "kth-stream-minheap" -> {
                int n=length();
                yield lines(pick(1, n+1), line(values(n, -9, 9)), line(values(length(), -10, 15)));
            }
            case "ct426-merge-lists" -> sample("merge-lists");
            case "flight-seat-diff" -> {
                int n=length();
                int[][] b=new int[pick(2, 6)][3];
                for(int[] r:b) {
                    r[0]=pick(1, n);
                    r[1]=pick(r[0], n);
                    r[2]=pick(1, 25);
                }
                yield lines(grid(b), n);
            }
            case "ct428-stream-median" -> sample("stream-median");
            case "limited-window-deques" -> lines(line(values(length(),-5,9)),pick(0,7));
            case "tree-successor-up" -> {
                int n=length();
                int[] a=distinct(n, -6, 20);
                yield lines(encode(shape(a, 0, n)), a[pick(0, n-1)]);
            }
            case "exact-k-minus" -> lines(line(values(length(),0,4)),pick(1,4));
            case "island-shape-dfs" -> {
                int[][] a=new int[pick(3, 6)][pick(3, 6)];
                for(int i=0;i<a.length;i++)a[i]=values(a[i].length, 0, 1);
                yield grid(a);
            }
            case "schedule-task-blocks" -> lines(word("ABCDE",pick(6,16)),pick(0,5));
            case "insertion-list-boundary" -> line(values(length(),-7,7));
            case "board-dictionary-trie" -> {
                String a=word("abc", 3), b=word("abc", 3), c=word("abc", 3);
                yield lines(a+" "+b+" "+c, a+" "+a.substring(0, 2)+" "+a+b.charAt(2)+" z");
            }
            case "delete-one-window" -> line(values(length(),0,1));
            case "gray-code-xor" -> number(1,6);
            case "split-tree-two-passes" -> {
                int n=length();
                yield encode(shape(values(n, 1, 80), 0, n));
            }
            case "repeat-ten-bits" -> {
                String a=word("ACGT", 11);
                yield a+word("ACGT", 3)+a;
            }
            case "parentheses-table" -> {
                StringBuilder b=new StringBuilder(number(0, 15));
                for(int i=0, n=pick(2, 4);i<n;i++)b.append(word("+-*", 1)).append(pick(0, 15));
                yield b.toString();
            }
            case "serialization-slots" -> {
                int a=pick(0, 99), b=pick(-12, 30);
                yield a+","+b+",#,#"+(random.nextBoolean()?",#":"");
            }
            case "fib-seq-roots" -> {
                int a=pick(1, 5), b=pick(6, 10);
                yield line(a, b, a+b, a+2*b, 2*a+3*b, 3*a+5*b);
            }
            case "random-node-reservoir" -> {
                int n=length();
                int[] draw=new int[n];
                for(int i=0;i<n;i++)draw[i]=pick(0, i);
                yield lines(line(values(n, -8, 25)), line(draw));
            }
            case "advantage-shuffle-ends" -> {
                int n=length();
                yield lines(line(values(n, 0, 15)), line(values(n, 0, 15)));
            }
            case "repeated-subtree-ids" -> {
                int x=pick(-5, 5), y=pick(6, 12);
                yield line(pick(-8, 9), x, x, y, y, y, y);
            }
            case "wiggle-turns" -> line(values(length(),-8,9));
            case "stone-game-parity" -> {
                int[] a=values(2*pick(1, 5), 1, 20);
                if(java.util.Arrays.stream(a).sum()%2==0)a[0]++;
                yield line(a);
            }
            case "measure-water-gcd" -> {
                int a=pick(2, 10), b=pick(2, 12);
                yield lines(a, b, pick(0, a+b+1));
            }
            case "partition-disjoint-greedy" -> {
                int[] a=values(length(), -3, 8);
                a[a.length-1]=pick(8, 12);
                yield line(a);
            }
            case "kth-fraction-count" -> {
                int[] primes={1, 2, 3, 5, 7, 11, 13, 17, 19};
                int n=pick(4, 9);
                yield lines(line(java.util.Arrays.copyOf(primes, n)), pick(1, n*(n-1)/2));
            }
            case "ct452-stock-once" -> sample("stock-once");
            case "card-ends-replace" -> {
                int n=length();
                yield lines(line(values(n, 1, 19)), pick(1, n));
            }
            case "paint-houses-rolling" -> {
                int[][] a=new int[length()][3];
                for(int i=0;i<a.length;i++)a[i]=values(3, 1, 22);
                yield grid(a);
            }
            case "avg-subtree-aggregate" -> {
                int n=length();
                yield encode(shape(values(n, 0, 35), 0, n));
            }
            case "h-index-counts" -> line(values(length(),0,15));
            case "jobs-finish-dp" -> {
                int[] a=values(length(), 0, 11), b=a.clone();
                for(int i=0;i<b.length;i++)b[i]+=pick(1, 6);
                yield lines(line(a), line(b), line(values(a.length, 1, 35)));
            }
            case "binary-path-bfs" -> {
                int n=pick(3, 6);
                int[][] a=new int[n][n];
                for(int i=0;i<n;i++)a[i]=values(n, 0, 1);
                a[0][0]=a[n-1][n-1]=0;
                yield grid(a);
            }
            case "common-letters-minimum" -> {
                StringJoiner a=new StringJoiner(" ");
                for(int i=0, n=pick(2, 5);i<n;i++)a.add(word("abcd", pick(3, 7))+"a");
                yield a.toString();
            }
            case "ugly-strip-primes" -> random.nextBoolean()?Integer.toString((1<<pick(0,10))*pick(1,8)):number(-3,700);
            case "remove-parentheses-pairs" -> word("aab()()()",pick(6,22));
            case "closed-island-boundary" -> {
                int m=pick(4, 7), n=pick(4, 7);
                int[][] a=new int[m][n];
                for(int i=0;i<m;i++)for(int j=0;j<n;j++)a[i][j]=i==0||j==0||i+1==m||j+1==n?1:pick(0, 1);
                yield grid(a);
            }
            case "subsets-multi-group" -> line(values(pick(3,7),-1,3));
            case "triangle-longest-triple" -> line(values(length(),1,24));
            case "tickets-live-plans" -> {
                int n=length();
                int[] days=new int[n];
                int day=0;
                for(int i=0;i<n;i++) {
                    day+=pick(1, 6);
                    days[i]=day;
                }
                yield lines(line(days), line(pick(2, 7), pick(5, 16), pick(12, 35)));
            }
            case "list-add-last-non-nine" -> {
                int[] a=values(length(), 0, 9);
                a[0]=pick(1, 9);
                int k=pick(1, a.length);
                for(int i=k;i<a.length;i++)a[i]=9;
                yield line(a);
            }
            case "monotone-repunits" -> number(0,1000000000);
            case "perimeter-shared-edges" -> {
                int[][] a=new int[pick(3, 6)][pick(3, 6)];
                for(int i=0;i<a.length;i++) {
                    int n=pick(1, a[i].length);
                    for(int j=0;j<n;j++)a[i][j]=1;
                }
                yield grid(a);
            }
            case "same-path-arms" -> {
                int n=length();
                yield encode(shape(values(n, 1, 3), 0, n));
            }
            case "range-cover-heap" -> {
                StringJoiner parts=new StringJoiner(";");
                for(int i=0, n=pick(2, 5);i<n;i++)parts.add(line(sorted(pick(2, 6), false)));
                yield parts.toString();
            }
            case "prune-zero-return" -> {
                int n=length();
                yield encode(shape(values(n, 0, 1), 0, n));
            }
            case "equations-weighted-union" -> {
                int a=pick(1, 9), b=pick(1, 9), c=pick(1, 9);
                yield lines("a b c d b c", line(a, b, c), "a d d a b b u a");
            }
            case "queen-count-halves" -> number(1,6);
            case "square-pair-pointers" -> number(0,480);
            case "encoding-reverse-trie" -> {
                String a=word("abc", 4), b=word("abcd", 3);
                yield a+" "+a.substring(1)+" "+a.substring(3)+" "+b;
            }
            case "erase-groups-stack" -> lines(word("abc",pick(8,24)),pick(2,4));
            case "url-reverse-scan" -> "%20"+word("ab20",pick(2,5))+"%20%20"+word("xy",4)+"%20java";
            case "mincut-expand" -> word("abc",pick(5,13));
            case "isomorphic-bijection" -> {
                String a=word("abc", pick(3, 9));
                yield lines(a, pick(0, 1)==0?a.replace('a', 'x').replace('b', 'y'):word("xyz", a.length()));
            }
            case "unique-char-count" -> word("abcde",pick(4,16));
            case "minute-bitmap" -> {
                StringJoiner out=new StringJoiner(" ");
                for(int j=0;j<6;j++) {
                    out.add(String.format(Locale.ROOT, "%02d:%02d", pick(0, 23), pick(0, 59)));
                }
                yield out.toString();
            }
            case "sparse-index" -> {
                int m=pick(1, 5), k=pick(1, 5), n=pick(1, 5);
                int[][] a=new int[m][k], b=new int[k][n];
                for(int[] row:a) {
                    row[pick(0, k-1)]=pick(-5, 5);
                }
                for(int[] row:b) {
                    row[pick(0, n-1)]=pick(-5, 5);
                }
                yield lines(grid(a), grid(b));
            }
            case "square-stick-mask" -> {
                int n=pick(1, 3);
                int[] a=values(n, 1, 6);
                int[] b=new int[4*n];
                for(int j=0;j<b.length;j++) {
                    b[j]=a[j%n];
                }
                if(pick(0, 1)==1) {
                    b[0]+=4;
                }
                shuffle(b);
                yield line(b);
            }
            case "rotate-kmp" -> {
                String a=word("abc", pick(4, 11));
                int k=pick(0, a.length()-1);
                yield lines(a, pick(0, 1)==0?a.substring(k)+a.substring(0, k):word("abc", a.length()));
            }
            case "robot-suffix" -> {
                int m=pick(3, 6), n=pick(3, 6);
                int[][] a=new int[m][n];
                for(int i=0;i<m;i++) {
                    for(int j=0;j<n;j++) {
                        a[i][j]=pick(0, 3)==0?1:0;
                    }
                }
                a[0][0]=0;
                a[m-1][n-1]=0;
                yield grid(a);
            }
            case "diagonal-row-heads" -> {
                StringJoiner a=new StringJoiner(";");
                int n=pick(3, 7);
                for(int i=0;i<n;i++) {
                    a.add(line(values(pick(1, 7), 1, 55)));
                }
                yield a.toString();
            }
            case "remove-value-write" -> lines(line(values(length(),0,4)),pick(0,4));
            case "remove-leaf-recursive" -> {
                int n=length();
                yield lines(encode(shape(values(n, 1, 3), 0, n)), pick(1, 3));
            }
            case "edit-once-scan" -> {
                String a=word("abc", pick(3, 9));
                int i=pick(0, a.length()-1);
                yield lines(a, pick(0, 1)==0?a.substring(0, i)+a.substring(i+1):word("abc", a.length()));
            }
            case "sum-range-prefix" -> {
                int n=length();
                int[][] qs=new int[pick(3, 6)][2];
                for(int[] q:qs) {
                    q[0]=pick(0, n-1);
                    q[1]=pick(q[0], n-1);
                }
                yield lines(line(values(n, -8, 8)), grid(qs));
            }
            case "utf8-needed" -> {
                int n=pick(1, 5);
                int[] bytes=new int[n*2];
                for(int i=0;i<n;i++) {
                    bytes[2*i]=pick(194, 223);
                    bytes[2*i+1]=pick(128, 191);
                }
                if(pick(0, 1)==0) {
                    bytes[pick(0, 2*n-1)]=255;
                }
                yield line(bytes);
            }
            case "multiply-recursive-half" -> lines(pick(2,50),pick(3,45));
            case "bottom-left-reverse" -> tree("invert");
            case "bipartite-queue" -> {
                int n=pick(4, 10);
                boolean[][] edge=new boolean[n][n];
                boolean even=pick(0, 1)==0;
                for(int i=0;i<n;i++) {
                    for(int j=i+1;j<n;j++) {
                        edge[i][j]=edge[j][i]=(!even||(i+j)%2==1)&&pick(0, 2)==0;
                    }
                }
                StringJoiner rows=new StringJoiner(";");
                for(boolean[] row:edge) {
                    StringJoiner tmp=new StringJoiner(" ");
                    for(int j=0;j<n;j++) {
                        if(row[j])tmp.add(""+j);
                    }
                    rows.add(tmp.length()==0?"[]":tmp.toString());
                }
                yield rows.toString();
            }
            case "two-windows-rolling" -> {
                int n=pick(6, 14), k=pick(1, n/2);
                yield lines(line(values(n, 0, 16)), k, pick(1, n-k));
            }
            case "ct496-hamming-clear" -> sample("hamming-clear");
            case "queue-max-monotone" -> {
                int x=pick(1, 30);
                yield "push_back "+x+" push_back "+pick(0, 20)+" max_value push_back "+x+" pop_front max_value pop_front max_value";
            }
            case "nary-codec-depth" -> {
                int[] x=values(length(), -12, 30);
                StringJoiner out=new StringJoiner(" ");
                out.add(Integer.toString(x[0]));
                int i=1;
                while(i<x.length) {
                    out.add("null");
                    int take=pick(1, Math.min(4, x.length-i));
                    for(int j=0;j<take;j++)out.add(Integer.toString(x[i++]));
                }
                yield out.toString();
            }
            case "ct499-reverse-words" -> sample("reverse-words");
            case "left-leaves-flag" -> tree("invert");
            default -> sample501(id);
        };
    }

    // Keep the generated bytecode of each switch below the JVM method size limit.
    private String sample501(String id) {
        return switch (id) {
            case "ct501-bounds" -> {
                int n = length();
                int[] keys = distinct(n, 0, 100);
                Arrays.sort(keys);
                yield encode(shape(keys, 0, n));
            }
            case "ct502-heap" -> {
                int[][] events = new int[length()][2];
                for (int[] e : events) {
                    e[0] = pick(1, 8);
                    e[1] = pick(e[0], 10);
                }
                yield grid(events);
            }
            case "ct509-peel" -> {
                int n = pick(2, 12);
                StringJoiner edges = new StringJoiner(";");
                for (int i = 1; i < n; i++) edges.add(line(pick(0, i-1), i));
                yield lines(n, edges);
            }
            case "ct503-regex-row" -> sample("regex-row");
            case "ct504-gap-binary" -> {
                int n=length(), gap=pick(0,n);
                yield line(IntStream.rangeClosed(0,n).filter(x->x!=gap).toArray());
            }
            case "ct505-vote" -> line(values(length(),-1,2));
            case "ct506-rolling" -> line(values(length(),-8,8));
            case "ct507-bfs" -> {
                int n = pick(3, 8);
                StringJoiner red = new StringJoiner(";"), blue = new StringJoiner(";");
                red.add("0 1");
                blue.add("1 2");
                int m = pick(1, 8);
                for (int i = 0; i < m; i++)
                    (random.nextBoolean() ? red : blue).add(line(pick(0, n-1), pick(0, n-1)));
                yield lines(n, red, blue);
            }
            case "ct508-window" -> lines(line(values(length(), 1, 9)), pick(0, 100));
            case "ct510-count" -> {
                String[] words = {"zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"};
                var text = new StringBuilder();
                int n = pick(1, 7);
                for (int i = 0; i < n; i++) text.append(words[pick(0, 9)]);
                int[] letters = shuffle(text.chars().toArray());
                yield new String(letters, 0, letters.length);
            }
            case "ct511-window" -> line(values(length(),0,1));
            case "ct513-parse-int" -> sample("parse-int");
            case "ct514-ends" -> word("abcde",pick(1,14));
            case "ct512-scan" -> {
                int n = pick(2, 9), target = pick(10, 40);
                yield lines(target, line(distinct(n, 0, target-1)), line(values(n, 1, 9)));
            }
            case "ct516-pair" -> {
                int limit = pick(3, 16);
                yield lines(line(values(length(), 1, limit)), limit);
            }
            case "ct517-dense" -> line(values(length(), 1, 7));
            case "ct515-lazy" -> lines("[["+pick(-9,9)+" []] ["+pick(-9,9)+" "+pick(-9,9)+"]]", "hasNext next hasNext hasNext next next hasNext");
            case "ct518-row" -> lines(line(values(length(),1,5)), line(values(length(),1,5)));
            case "ct520-jump" -> word("xy",pick(1,3)) + "(" + word("abc",pick(1,5)) + "("
                    + word("uvw",pick(1,4)) + ")" + word("gh",pick(1,3)) + ")()";
            case "ct523-podium" -> line(values(length(),-4,4));
            case "ct524-binary" -> {
                int[] a=IntStream.rangeClosed(1,20).filter(i->random.nextBoolean()).toArray();
                yield lines(a.length==0?"1":line(a),pick(1,16));
            }
            case "ct528-perm" -> line(values(4,0,9));
            case "ct522-frontier" -> line(values(length(), 1, 5));
            case "ct525-flags" -> {
                String decimal = number(0, 99)+"."+number(0, 99);
                yield (random.nextBoolean() ? "-" : "+") + decimal + "e" + (random.nextBoolean() ? number(0, 9) : word("e+x.", 2));
            }
            case "ct527-paint" -> {
                int n = pick(3, 8);
                var pairs = new StringJoiner(";");
                for (int i=1; i<n; i++) for (int j=i+1; j<=n; j++)
                    if (pick(0, 2) == 0) pairs.add(line(i, j));
                yield lines(n, pairs.length() == 0 ? "[]" : pairs);
            }
            case "ct521-splice" -> { int n=pick(3,10), a=pick(1,n-2); yield lines(line(values(n,0,9)),a,pick(a,n-2),line(values(length(),0,9))); }
            case "ct526-pairs" -> { int n=length(); String a=encode(shape(distinct(n,0,99),0,n)); yield lines(a, random.nextBoolean()?a:encode(shape(distinct(n,0,99),0,n))); }
            case "ct529-intersection" -> sample("intersection");
            case "ct534-mod" -> number(1,40);
            case "ct535-back" -> word("abCD",length())+" ".repeat(pick(1,3))+word("yz",pick(1,7));
            case "ct537-length" -> number(1,400);
            case "ct531-index" -> {
                int[] a = values(length(), -2, 2);
                int[] targets = new int[pick(2, 6)], draws = new int[targets.length];
                for (int i = 0; i < targets.length; i++) {
                    targets[i] = a[random.nextInt(a.length)];
                    int m = 0;
                    for (int x : a) if (x == targets[i]) m++;
                    draws[i] = random.nextInt(m);
                }
                yield lines(line(a), line(targets), line(draws));
            }
            case "ct532-gates" -> number(1, 32);
            case "ct539-gates" -> number(1, 16);
            case "ct540-order" -> {
                var words = new ArrayList<String>();
                int n = pick(3, 7);
                for (int i = 0; i < n; i++) words.add(word("abcd", pick(1, 4)));
                if (random.nextBoolean()) words.sort(null);
                yield String.join(" ", words);
            }
            case "ct533-path" -> { int n=length(); yield encode(shape(values(n,0,50),0,n)); }
            case "ct536-sort" -> { int n=length(); yield encode(shape(values(n,0,20),0,n)); }
            case "ct538-calculator-ii" -> sample("calculator-ii");
            case "ct541-reach" -> {
                String a=word("abc",2), b=word("abc",3);
                yield String.join(" ",a,b,b+a,a+b,word("abc",6));
            }
            case "ct542-symmetry" -> number(1,40);
            case "ct546-halves" -> line(values(pick(2,10),0,12));
            case "ct543-buckets" -> {
                var order = new StringBuilder();
                for (int i : distinct(pick(1, 6), 0, 5)) order.append((char)('a' + i));
                yield lines(order, word("abcdefgh", length()));
            }
            case "ct545-first" -> line(values(length(), 0, 4));
            case "ct548-reach" -> line(pick(1, 8), pick(1, 8), pick(0, 10));
            case "ct544-connect-level-tail" -> line(values((1<<pick(2,4))-1,1,20));
            case "ct547-reverse" -> sample("bst-difference-stack");
            case "ct549-level" -> lines(pick(2,4),pick(0,9));
            case "ct550-divisor" -> random.nextBoolean()?Integer.toString((int)Math.pow(3,pick(0,19))):number(-30,4000);
            default -> sample551(id);
        };
    }

    private String sample551(String id) {
        return switch (id) {
            case "ct551-reach" -> {
                int[][] clips=new int[length()][2];
                for(int[] c:clips){c[0]=pick(0,6);c[1]=pick(c[0],10);}
                clips[0][0]=0;
                yield lines(grid(clips),pick(3,10));
            }
            case "ct552-series" -> number(0,80);
            case "ct553-window" -> word("aabbc",pick(2,18));
            case "ct554-seen" -> line(values(length(), -8, 16));
            case "ct555-maxima" -> {
                int n = pick(2, 5);
                int[][] a = new int[n][];
                for (int i=0; i<n; i++) a[i] = values(n, 0, 12);
                yield grid(a);
            }
            case "ct556-stack" -> {
                int[][] a = new int[3][3];
                int[] order = distinct(4, 0, 8);
                for (int i=0; i<4; i++) a[order[i]/3][order[i]%3] = i<2 ? i+1 : pick(-1, 0);
                yield grid(a);
            }
            case "ct560-tree" -> {
                int n = length();
                int[] pid = distinct(n, 1, 100), ppid = new int[n];
                for (int i=1; i<n; i++) ppid[i] = pid[pick(0, i-1)];
                yield lines(line(pid), line(ppid), pid[pick(0, n-1)]);
            }
            case "ct557-sweeps" -> sample("unsorted-two-sweeps");
            case "ct558-post" -> { int n=length(); yield encode(shape(new int[n],0,n)); }
            case "ct559-write" -> { int[] a=values(2*length(),0,20); for (int i=0;i<a.length;i++) a[i]=a[i]*2+i%2; yield line(shuffle(a)); }
            case "ct562-pairs" -> line(values(length(),-3,5));
            case "ct565-halves" -> {
                int[] a=values(length(),0,4);
                for(int i=1;i<a.length;i+=2)a[i]+=5;
                yield line(shuffle(a));
            }
            case "ct568-dedup-letters-stack" -> sample("dedup-letters-stack");
            case "ct570-ordinal" -> lines(java.time.LocalDate.of(1971,1,1).plusDays(pick(0,46600)),java.time.LocalDate.of(1971,1,1).plusDays(pick(0,46600)));
            case "ct561-sides" -> grid(new int[][]{values(2, -6, 6), values(2, -6, 6), values(2, -6, 6), values(2, -6, 6)});
            case "ct563-nearest" -> {
                int n = pick(3, 6);
                var edges = new StringJoiner(";");
                for (int i=1; i<=n; i++) for (int j=1; j<=n; j++)
                    if (i != j && (j == i+1 || pick(0, 2) == 0)) edges.add(line(i, j, pick(0, 9)));
                yield lines(line(n, pick(1, n)), edges);
            }
            case "ct569-labels" -> {
                int n = pick(2, 4);
                int[][] a = new int[n][];
                for (int i=0; i<n; i++) a[i] = values(n, 0, 1);
                yield grid(a);
            }
            case "ct564-branch" -> lines(sample("bst-difference-stack"), pick(-10,15));
            case "ct566-skip" -> { int[] a=values(length(),0,3); yield lines(line(a),a[pick(0,a.length-1)]); }
            case "ct567-skip" -> { int[] a=distinct(length(),0,20); yield lines(line(a),a[pick(0,a.length-1)]); }
            case "ct571-xor" -> {
                int n=length(), x=pick(1,n-1), y=pick(x+1,n);
                yield line(shuffle(IntStream.rangeClosed(1,n).filter(v->v!=x && v!=y).toArray()));
            }
            case "ct572-diagonal" -> word("abcd",pick(2,14));
            case "ct574-prefix" -> java.time.LocalDate.of(1971,1,1).plusDays(pick(0,46600)).toString();
            case "ct579-greedy" -> {
                int a=pick(1,12);
                yield lines(a,pick(a/2,2*a+2));
            }
            case "ct573-lower" -> {
                var names = new LinkedHashSet<String>();
                int n = pick(4, 9);
                while (names.size() < n) names.add(word("abcd", pick(2, 6)));
                yield lines(String.join(" ", names), random.nextBoolean() ? names.iterator().next() : word("abcd", 4));
            }
            case "ct578-threshold" -> {
                int m = pick(2, 4), n = pick(2, 4);
                int[][] a = new int[m][];
                for (int i = 0; i < m; i++) a[i] = values(n, 1, 20);
                yield grid(a);
            }
            case "ct580-binary" -> {
                int[] a = values(length(), -3, 3);
                Arrays.sort(a);
                int[] b = new int[a.length];
                int offset = random.nextInt(a.length);
                for (int i = 0; i < b.length; i++) b[i] = a[(i+offset)%a.length];
                yield lines(line(b), pick(-4, 4));
            }
            case "ct575-bst-difference-stack" -> sample("bst-difference-stack");
            case "ct576-delta" -> { int n=length(); yield lines(word("012345",n),word("012345",n)); }
            case "ct577-pair" -> lines(line(values(length(),1,40)), pick(2,80));
            case "ct582-interval" -> lines(line(values(pick(2,7),1,15)),pick(2,4));
            case "ct585-order" -> {
                int[][] box=new int[length()][3];
                for(int i=0;i<box.length;i++)box[i]=values(3,1,9);
                yield grid(box);
            }
            case "ct587-extremes" -> {
                int[][] a=new int[pick(1,4)][pick(1,4)];
                for(int i=0;i<a.length;i++)a[i]=values(a[0].length,-3,3);
                yield grid(a);
            }
            case "ct590-window" -> lines(pick(1,9),pick(0,15));
            case "ct581-zeros", "ct589-land" -> {
                int n = pick(2, 5), m = id.equals("ct581-zeros") ? pick(2, 5) : n;
                int[][] a = new int[m][];
                for (int i=0; i<m; i++) a[i] = values(n, 0, 1);
                a[pick(0,m-1)][pick(0,n-1)] = 0;
                yield grid(a);
            }
            case "ct583-contacts" -> {
                int n = pick(3, 7);
                StringJoiner out = new StringJoiner("\n");
                out.add(Integer.toString(n));
                for (int i=0; i<n; i++) {
                    String name = random.nextBoolean() ? "Ana" : "Leo";
                    String prefix = name.equals("Ana") ? "a" : "l";
                    StringJoiner row = new StringJoiner(" ");
                    row.add(name);
                    for (int j : distinct(pick(1, 3), 0, 6)) row.add(prefix+j+"@x.com");
                    out.add(row.toString());
                }
                yield out.toString();
            }
            case "ct588-keys" -> {
                int n = pick(3, 8);
                StringJoiner out = new StringJoiner("\n");
                out.add(Integer.toString(n));
                for (int i=0; i<n; i++) out.add(line(distinct(pick(0, 3), 0, n-1)));
                yield out.toString();
            }
            case "ct584-prefix" -> word("abC12",pick(1,6));
            case "ct586-root" -> number(0,10000);
            case "ct594-rolling" -> {
                int[][] a=new int[pick(2,6)][pick(2,6)];
                for(int[] row:a) for(int j=0;j<row.length;j++)row[j]=pick(0,3)==0?0:1;
                yield grid(a);
            }
            case "ct595-offset" -> number(0,90000);
            case "ct596-masks" -> {
                String[] a=new String[length()];
                for(int i=0;i<a.length;i++)a[i]=word("abcdefghi",pick(1,6));
                yield String.join(" ",a);
            }
            case "ct598-waves" -> {
                int n = pick(3, 5);
                int[][] a = new int[n][n];
                int gap = pick(1, n-2);
                for (int j = 0; j < n; j++) {
                    if (j == 0 || random.nextBoolean()) a[0][j] = 1;
                    else break;
                }
                for (int j = n-1; j >= 0; j--) {
                    if (j == n-1 || random.nextBoolean()) a[gap+1][j] = 1;
                    else break;
                }
                yield grid(a);
            }
            case "ct599-reverse" -> {
                int m = pick(2, 4), n = pick(2, 4);
                int[][] a = new int[m][];
                for (int i = 0; i < m; i++) a[i] = values(n, 0, 6);
                yield grid(a);
            }
            case "ct600-score" -> {
                int n = pick(2, 8), candidate = pick(1, n);
                boolean valid = random.nextBoolean();
                var pairs = new StringJoiner(";");
                for (int i = 1; i <= n; ++i) for (int j = 1; j <= n; ++j)
                    if (i != j && (!valid || i != candidate) && ((valid && j == candidate) || pick(0, 4) == 0))
                        pairs.add(line(i, j));
                yield lines(n, pairs.length() == 0 ? "[]" : pairs);
            }
            case "ct591-stack" -> line(values(length(),1,20));
            case "ct592-depth" -> "(".repeat(2)+"()".repeat(pick(1,5))+"))"+"()".repeat(pick(0,4));
            case "ct597-stack" -> { String p=random.nextBoolean()?"&":"|"; StringJoiner list=new StringJoiner(",",p+"(",")"); for(int i=0;i<6;i++) list.add(List.of("t","f","!(f)","&(f,t)","|(t,f)").get(pick(0,4))); yield list.toString(); }
            default -> sample601(id);
        };
    }

    private String sample601(String id) {
        return switch (id) {
            case "ct601-ugly-three" -> sample("ugly-three");
            case "ct605-next" -> lines(pick(2,6),pick(6,30));
            case "ct606-groups" -> {
                int n=pick(3,8);
                yield lines(line(values(n,1,25)),pick(1,n));
            }
            case "ct608-keep" -> lines(word("abc",length()),word("abc",length()));
            case "ct602-delta" -> {
                int[][] a = new int[pick(2, 6)][3];
                for (int[] x : a) {
                    x[0] = pick(1, 6);
                    x[1] = pick(0, 9);
                    x[2] = pick(x[1]+1, 12);
                }
                yield lines(grid(a), pick(4, 14));
            }
            case "ct604-meet" -> {
                int[] a = {1, 2, 3, 4, 5, 0};
                int[][] next = {{1,3},{0,2,4},{1,5},{0,4},{1,3,5},{2,4}};
                int hole = 5;
                for (int i = pick(1, 7); i > 0; i--) {
                    int p = next[hole][pick(0, next[hole].length-1)];
                    a[hole] = a[p];
                    a[p] = 0;
                    hole = p;
                }
                yield line(a[0],a[1],a[2]) + ";" + line(a[3],a[4],a[5]);
            }
            case "ct609-positions" -> {
                var words = new StringJoiner(" ");
                for (int i = length(); i > 0; i--) words.add(word("abcd", pick(1, 5)));
                yield lines(word("abcd", 10), words);
            }
            case "ct603-order" -> lines(sample("bst-difference-stack"),pick(-10,30));
            case "ct607-swap" -> lines(word("abcxyz",length()),pick(1,7));
            case "ct610-chain" -> { int x=pick(1,90); yield "1 "+x+";1 "+(x+17)+";0 "+x+";2 "+x+";0 "+(x+17); }
            case "ct615-pack" -> {
                String[] a=new String[length()];
                for(int i=0;i<a.length;i++)a[i]=word("01",pick(1,5));
                yield lines(String.join(" ",a),pick(2,8),pick(2,8));
            }
            case "ct618-delete" -> {
                String w=word("abc",3);
                yield w+" "+w.substring(0,1)+" "+word("abc",2)+" "+w.substring(0,2)+" "+word("abc",4);
            }
            case "ct620-last" -> word("abc",pick(4,18));
            case "ct613-corners" -> {
                int x = pick(-4, 0), y = pick(-4, 0), a = pick(1, 3), b = pick(1, 3);
                int gap = pick(-1, 1);
                yield grid(new int[][]{{x,y,a,6},{a+gap,y,6,b},{a,b,6,6}});
            }
            case "ct614-queue", "ct616-nearest" -> {
                int m = pick(2, 5), n = pick(2, 5);
                int[][] a = new int[m][n];
                for (int[] row : a) for (int j = 0; j < n; ++j) row[j] = pick(0, 3) == 0 ? 1 : 0;
                int r = pick(0,m-1), c = pick(0,n-1);
                a[r][c] = a[m-1][n-1] = 0;
                yield lines(grid(a), line(r,c), line(m-1,n-1));
            }
            case "ct611-runs" -> line(values(length(),0,3));
            case "ct612-level" -> tree("invert");
            case "ct617-scan" -> lines(word("abc",length()),"ab ba abc ac ca");
            case "ct619-scan" -> word("a&",length())+"&lt;&amp;gt;"+word("gt;",length());
            case "ct623-extend" -> line(values(pick(4,7),-2,3));
            case "ct624-sum" -> line(values(length(),-3,3));
            case "ct628-suffix" -> lines(word("abc",pick(2,7)),word("abc",pick(2,7)));
            case "ct629-counts" -> line(values(length(),-2,4));
            case "ct621-previous" -> {
                String pattern = word("abcd", pick(3, 8));
                String[] a = {"ant", "bee", "cat", "dog"};
                var words = new StringJoiner(" ");
                for (int i = 0; i < pattern.length(); ++i)
                    words.add(a[pattern.charAt(i)-'a']);
                if (random.nextBoolean()) words.add("fox");
                yield lines(pattern, words);
            }
            case "ct627-permit" -> line(shuffle(new int[]{1, 2, 3}));
            case "ct630-postorder" -> {
                String[] airports = {"JFK", "LAX", "ATL", "SFO"};
                int[] order = shuffle(IntStream.range(0, pick(2, 6)).toArray());
                String[] tickets = new String[order.length];
                String from = "JFK";
                for (int i : order) {
                    String to = airports[pick(0, 3)];
                    tickets[i] = from + " " + to;
                    from = to;
                }
                yield String.join(" ", tickets);
            }
            case "ct622-depth" -> sample("nary-codec-depth");
            case "ct625-level" -> sample("level");
            case "ct626-ends" -> word("abcUeKIO",length());
            case "ct632-row" -> {
                int[][] a=new int[pick(2,5)][pick(2,5)];
                for(int i=0;i<a.length;i++)a[i]=values(a[0].length,1,12);
                yield grid(a);
            }
            case "ct635-lower" -> lines(line(values(length(),1,30)),line(values(pick(1,5),1,30)));
            case "ct638-last" -> lines(line(distinct(pick(2,6),1,9)),pick(3,15));
            case "ct633-heap" -> lines(line(values(length(), 1, 20)), pick(0, 18), pick(0, 3));
            case "ct636-states" -> {
                int x = pick(1, 10);
                int[] f = Arrays.stream(distinct(3, 1, 10)).filter(y -> y != x).toArray();
                yield lines(line(f), pick(1, 4), pick(1, 4), x);
            }
            case "ct639-paint" -> {
                int m = pick(2, 5), n = pick(2, 5);
                int[][] a = new int[m][];
                for (int i = 0; i < m; ++i) a[i] = values(n, 0, 2);
                yield lines(grid(a), pick(0, m-1), pick(0, n-1), pick(1, 4));
            }
            case "ct640-stack" -> {
                int n = pick(3, 6);
                int[] order = shuffle(IntStream.range(1,n-1).toArray());
                int[][] a = new int[n][n];
                int[] v = new int[n];
                System.arraycopy(order, 0, v, 1, n-2);
                v[n-1] = n-1;
                for (int i = 0; i < n; i++)
                    for (int j = i+1; j < n; j++)
                        if (random.nextBoolean()) a[v[i]][v[j]] = 1;
                yield grid(a);
            }
            case "ct631-index" -> lines("aa ba ab "+word("ab",pick(1,7)),"a b aa","b a a");
            case "ct634-stock" -> lines(word("abc",length()),"ab a aa bbc c");
            case "ct637-bfs" -> sample("ct509-peel");
            case "ct641-diff" -> line(values(length(),-4,4));
            case "ct642-pow-binary" -> sample("pow-binary");
            case "ct648-area" -> {
                int m=pick(2,6), n=pick(2,6);
                int[][] a=new int[m][n], q=new int[pick(2,5)][4];
                for(int i=0;i<m;i++)a[i]=values(n,-9,9);
                for(int[] v:q){v[0]=pick(0,m-1); v[1]=pick(0,n-1); v[2]=pick(v[0],m-1); v[3]=pick(v[1],n-1);}
                yield lines(grid(a),grid(q));
            }
            case "ct649-singleton-fsm" -> sample("singleton-fsm");
            case "ct643-insert" -> {
                int n = length();
                int[] h = values(n,1,6), order = shuffle(IntStream.range(0,n).toArray());
                int[][] a = new int[n][2];
                for (int i = 0; i < n; ++i) {
                    int[] p = a[order[i]];
                    p[0] = h[i];
                    for (int j = 0; j < i; ++j) if (h[j] >= h[i]) p[1]++;
                }
                yield grid(a);
            }
            case "ct644-polar" -> lines(pick(1, 20), pick(-10, 10), pick(-10, 10), pick(1, 2147483646));
            case "ct646-merge" -> {
                var records = new StringJoiner(";");
                int n = pick(1, 4);
                for (int i = 1; i <= n; ++i) {
                    int start = pick(0,5);
                    for (int j = pick(1, 3); j > 0; --j) {
                        int end = start + pick(1, 5);
                        records.add(line(i, start, end));
                        start = end + pick(0, 6);
                    }
                }
                yield records.toString();
            }
            case "ct645-stack" -> line(distinct(length(),0,50));
            case "ct647-carry" -> { int[] a=values(length(),0,9); a[0]=pick(1,9); if(random.nextBoolean())a[a.length-1]=9; yield line(a); }
            case "ct650-groups" -> lines(line(values(pick(1,8)*2,-9,9)),pick(1,7));
            default -> sample651(id);
        };
    }

    private String sample651(String id) {
        return switch (id) {
            case "ct651-sides" -> line(values(length(),-4,4));
            case "ct653-window" -> lines(pick(2,6),pick(3,8),pick(5,20));
            case "ct657-search" -> {
                int[] a=distinct(length(),1,30);
                Arrays.sort(a);
                yield lines(line(a),pick(1,16));
            }
            case "ct658-greedy" -> line(values(length(),0,9));
            case "ct654-heap" -> {
                int[][] points = new int[length()][2];
                for (int[] p : points) {
                    p[0] = pick(-6, 6);
                    p[1] = pick(-6, 6);
                }
                yield lines(grid(points), pick(1, points.length));
            }
            case "ct659-mirror" -> number(1, 9999999);
            case "ct660-union" -> {
                int m = pick(2, 5), n = pick(2, 5);
                int[][] a = new int[length()][2];
                for (int[] p : a) {
                    p[0] = pick(0, m-1);
                    p[1] = pick(0, n-1);
                }
                yield lines(m,n,grid(a));
            }
            case "ct652-suffix" -> { int n=length(); yield lines(word("abxyz",n),line(values(n,0,100))); }
            case "ct655-level" -> line(values(length(),1,100));
            case "ct656-borrow" -> sample("base36-carry");
            case "ct665-first" -> {
                int a=pick(0,25), b=pick(0,25);
                StringBuilder digits=new StringBuilder().append(a).append(b);
                for(int i=0;i<5;i++){int c=a+b;digits.append(c);a=b;b=c;}
                yield digits.toString();
            }
            case "ct667-scan" -> {
                String w=word("abcd",pick(4,18));
                yield lines(w,w.charAt(pick(0,w.length()-1)));
            }
            case "ct669-value" -> {
                int m=pick(2,9), n=pick(2,9);
                yield lines(m,n,pick(1,m*n));
            }
            case "ct661-sign" -> {
                int n = length();
                yield line(values(n, 1, n));
            }
            case "ct662-append" -> word("abXY%中", length()) + " ".repeat(pick(1, 3)) + word("abc 有", 5);
            case "ct663-groups" -> Integer.toUnsignedString(random.nextInt());
            case "ct664-swap" -> line(values(length(),-3,5));
            case "ct666-reverse" -> { int a=pick(10,70); yield line(a,a-4,a+5,a-6,a-2,a+2,a+9); }
            case "ct668-seen" -> line(values(length(),0,3));
            case "ct670-depth" -> sample("depth");
            case "ct671-decimal" -> {
                int[] b=values(pick(2,8),0,9);
                b[0]=pick(1,9);
                yield lines(pick(2,3000),line(b));
            }
            case "ct675-pairs" -> number(2,500);
            case "ct680-gain" -> line(values(length(),-9,12));
            case "ct677-rounds" -> {
                int n = pick(3, 5);
                var flights = new StringJoiner(";");
                for (int i = 0; i < n; ++i)
                    for (int j = 0; j < n; ++j)
                        if (i != j && (i + 1 == j || (i < j && random.nextBoolean())))
                            flights.add(line(i,j,pick(1,50)));
                yield lines(n, flights, 0, n-1, pick(0,n-1));
            }
            case "ct678-doors" -> {
                char[] a = "SOTM.....".toCharArray();
                a[4] = random.nextBoolean() ? 'M' : '#';
                a[5] = random.nextBoolean() ? '.' : '#';
                int[] p = shuffle(IntStream.range(0,9).toArray());
                var result = new StringBuilder();
                for (int i = 0; i < 9; ++i) {
                    if (i == 3 || i == 6) result.append(' ');
                    result.append(a[p[i]]);
                }
                yield result.toString();
            }
            case "ct679-last" -> lines(line(values(length(), -4, 4)), pick(0, 6));
            case "ct672-buckets" -> lines(word("ab",length())+" bb","a aa aaa aaaa abba");
            case "ct673-stack" -> { int n=length(); yield lines(line(values(n,0,9)),pick(1,n)); }
            case "ct674-merge-arrays" -> sample("merge-arrays");
            case "ct676-net" -> lines(pick(4,30),pick(2,6));
            case "ct683-parts" -> {
                String a=word("abc",pick(3,6));
                yield lines(a,random.nextBoolean()?reversed(a):word("abc",a.length()));
            }
            case "ct685-ends" -> lines(line(values(length(),1,12)),pick(4,21));
            case "ct690-gap" -> {
                int x=pick(1,12);
                yield line(0,x,x,x,x+1,x+2,x+3,x+4);
            }
            case "ct681-clamp" -> {
                int x = pick(-6,2), y = pick(-6,2);
                yield line(pick(1,5), pick(-5,5), pick(-5,5), x, y, x+pick(1,5), y+pick(1,5));
            }
            case "ct684-rows" -> {
                int m = pick(2,6), n = pick(2,6);
                int[][] a = new int[m][];
                for (int i=0; i<m; i++) a[i] = values(n,0,1);
                yield grid(a);
            }
            case "ct686-floyd" -> {
                int n = pick(3,6);
                var roads = new StringJoiner(";");
                for (int i=0; i<n; i++)
                    for (int j=i+1; j<n; j++)
                        if (i+1==j || random.nextBoolean()) roads.add(line(i,j,pick(1,9)));
                yield lines(n, roads, pick(2,15));
            }
            case "ct689-lookup" -> {
                int[] xy = distinct(2,1,9);
                int sum = pick(10,25), extra = pick(1,12);
                yield lines(line(shuffle(new int[]{xy[0],sum-xy[1],extra})), line(shuffle(new int[]{xy[1],sum-xy[0],extra})));
            }
            case "ct682-level" -> tree("invert");
            case "ct687-leaves" -> line(110+pick(0,9),210+pick(0,9),220+pick(0,9),310+pick(0,9),340+pick(0,9));
            case "ct688-lazy" -> lines(pick(1,3),"1 7 0;1 5 0;2 "+pick(1,4)+" "+pick(1,9)+";0 0 0;0 0 0");
            case "ct695-sign" -> line(values(length(),-3,3));
            case "ct697-slide" -> lines(line(values(length(),1,9)),pick(1,6),pick(3,7));
            case "ct699-carry" -> {
                int[] a=values(length(),0,1), b=values(length(),0,1);
                a[0]=b[0]=1;
                yield lines(line(a),line(b));
            }
            case "ct700-tree" -> {
                int low=pick(-8,0);
                yield lines(line(values(length(),-6,6)),low,pick(0,8));
            }
            case "ct692-days" -> lines(line(values(length(),1,30)),pick(1,4),pick(1,4));
            case "ct693-ends" -> {
                int n = pick(3,12);
                yield lines(n,pick(1,n-1));
            }
            case "ct694-steps" -> {
                int[] a = new int[length()];
                for (int i=0; i<a.length; i++) a[i] = pick(0,2)==0 ? pick(-2,-1) : pick(1,6);
                int[][] blocks = new int[pick(2,7)][];
                for (int i=0; i<blocks.length; i++) blocks[i] = values(2,-4,4);
                yield lines(line(a),grid(blocks));
            }
            case "ct691-post" -> tree("invert");
            case "ct696-stack" -> line(distinct(length(),1,20));
            case "ct698-split" -> number(2,4);
            default -> sample701(id);
        };
    }

    private String sample701(String id) {
        return switch (id) {
            case "ct704-split" -> lines(line(values(length(),0,20)),pick(1,10));
            case "ct705-ends" -> {
                String w=word("abc",pick(1,4));
                yield lines(word("abc",2)+w.repeat(pick(1,4))+word("abc",3),w);
            }
            case "ct706-columns" -> {
                int[] p={2,3,5,7,11,13};
                yield lines(pick(3,15),line(Arrays.copyOf(p,pick(1,6))));
            }
            case "ct707-bits" -> number(2,5000);
            case "ct702-binary" -> {
                int n = length();
                yield lines(line(values(n, 0, 24)), pick(1, n*(n-1)/2));
            }
            case "ct703-two" -> lines(line(values(length(),1,20)), line(values(length(),1,20)), pick(3,38));
            case "ct709-max" -> line(shuffle(IntStream.range(0,length()).toArray()));
            case "ct701-xor" -> line(values(2,-10,10));
            case "ct708-fold" -> line(values(length(),0,1));
            case "ct710-partition-list-tails" -> sample("partition-list-tails");
            case "ct712-length" -> number(1,8);
            case "ct714-columns" -> line(values(length(),0,63));
            case "ct716-tails" -> {
                int n=length();
                yield lines(line(values(n,1,9)),line(values(n,1,9)));
            }
            case "ct715-longest" -> {
                int[][] a = new int[pick(1, 7)][];
                for (int i=0; i<a.length; ++i) a[i]=values(3,1,20);
                yield grid(a);
            }
            case "ct718-zero" -> {
                char[] a = "SBT......".toCharArray();
                if(random.nextBoolean()) a[4]='#';
                int[] p=shuffle(IntStream.range(0,9).toArray());
                var result = new StringBuilder();
                for(int i=0;i<p.length;++i) {
                    if(i==3 || i==6) result.append(' ');
                    result.append(a[p[i]]);
                }
                yield result.toString();
            }
            case "ct720-kruskal" -> {
                int n=pick(2,6);
                var edges=new StringJoiner(";");
                for(int i=1;i<=n;i++) for(int j=i+1;j<=n;j++)
                    if(i+1==j || random.nextBoolean()) edges.add(line(i,j,pick(0,18)));
                yield lines(n,edges);
            }
            case "ct711-boundary" -> { int[] a=values(length(),0,9); Arrays.sort(a); yield line(a); }
            case "ct713-recursive" -> "(let a "+pick(1,9)+" b (mult a "+pick(2,8)+") (add b (let a 2 (mult a a))))";
            case "ct717-starts" -> { int v=pick(1,9); yield lines(line(v,2,3),line(1,v,4,2,1,2,1,3)); }
            case "ct719-down" -> tree("invert");
            case "ct723-prefix" -> {
                String a=word("abc",pick(1,3));
                yield "{a,c}"+a+"{d,b,a}"+word("xyz",2);
            }
            case "ct726-cross" -> {
                int[][] p=new int[pick(3,8)][2];
                int[] xs=distinct(p.length,-12,12);
                for(int i=0;i<p.length;i++){p[i][0]=xs[i];p[i][1]=pick(-9,9);}
                yield grid(p);
            }
            case "ct722-gates" -> number(1, 16);
            case "ct728-urgent" -> line(values(length(), 0, 3));
            case "ct730-lazy" -> lines(2,2,6, "set A1 " + pick(-10,10), "set B1 " + pick(-10,10),
                    "sum A2 A1:B1", "sum B2 A2 A1", "set A1 " + pick(2,20), "get B2");
            case "ct721-diff" -> { String w=word("abc",length()); yield lines(w,w.substring(1,2)+w.charAt(0)+w.substring(2)); }
            case "ct724-prefix" -> "root;>a;>>"+word("abc",length())+".txt;>file.x";
            case "ct725-bound" -> { int x=pick(10,80); yield line(x,x-5,x-7,x-2,x+2,x+6); }
            case "ct727-cycle-entry" -> sample("cycle-entry");
            case "ct729-lists" -> lines("a b c "+word("abc",3)+" b a","a b c","b c a");
            case "ct732-last" -> lines(line(values(length(),0,9)),pick(1,4),pick(5,8));
            case "ct733-count" -> line(values(length(),0,9));
            case "ct734-count" -> lines(line(values(length(),1,9)),pick(1,4));
            case "ct740-pairs" -> lines(word("abcdef",length()),pick(1,7));
            case "ct731-strips" -> {
                int[][] a=new int[pick(2,5)][4];
                for(int[] r:a) {
                    r[0]=pick(0,6);
                    r[1]=pick(0,6);
                    r[2]=pick(r[0]+1,10);
                    r[3]=pick(r[1]+1,10);
                }
                yield grid(a);
            }
            case "ct735-coast" -> {
                int m=pick(3,6), n=pick(3,6);
                int[][] a=new int[m][];
                for(int i=0;i<m;i++) a[i]=values(n,0,1);
                yield grid(a);
            }
            case "ct739-group" -> lines("3 1 2", "Sales IT HR", "Jim Mary Sam Pam Kim Bob", line(values(6,1,5)),line(values(6,1,3)));
            case "ct736-stack" -> line(values(length(),1,20));
            case "ct737-depth" -> sample("nary-codec-depth");
            case "ct738-post" -> tree("invert");
            case "ct743-half" -> number(4,32);
            case "ct744-window" -> lines(line(values(length(),0,3)),line(distinct(pick(1,3),0,3)));
            case "ct747-clear" -> lines(pick(0,255),pick(0,255));
            case "ct741-locks" -> number(1,4);
            case "ct745-once" -> word("GLRG", length());
            case "ct746-align" -> lines(pick(0,254)+"."+pick(0,255)+"."+pick(0,255)+"."+pick(0,255),pick(1,96));
            case "ct748-candidate" -> {
                int n=pick(2,7), person=pick(-1,n-1);
                int[][] a=new int[n][];
                for (int i=0;i<n;++i) a[i]=values(n,0,1);
                if(person>=0) for(int i=0;i<n;i++) {
                    a[i][person]=1;
                    a[person][i]=0;
                }
                yield grid(a);
            }
            case "ct749-top" -> line(values(length(),0,6));
            case "ct742-two" -> line(values(length(),1,30));
            case "ct750-set" -> line(values(2*pick(2,6),-2,3));
            default -> sample751(id);
        };
    }

    private String sample751(String id) {
        return switch (id) {
            case "ct751-sort" -> line(values(length(),0,5));
            case "ct754-delete" -> lines(word("abcxyz",length()),word("abcxyz",length()));
            case "ct757-search" -> {
                int n=length();
                yield lines(line(values(n,1,18)),pick(0,n-1));
            }
            case "ct752-run" -> {
                int[] a=values(length(),-2,2);
                int i=pick(0,a.length-3);
                a[i+1]=a[i+2]=a[i];
                yield line(a);
            }
            case "ct753-path" -> {
                int[][] a=new int[3][3];
                for(int i:distinct(pick(3,7),0,8)) a[i/3][i%3]=pick(1,20);
                yield grid(a);
            }
            case "ct756-counts" -> {
                int m=pick(2,6), n=pick(2,6);
                int[][] a=new int[m][];
                for(int i=0;i<m;i++) a[i]=values(n,0,1);
                yield grid(a);
            }
            case "ct755-stack" -> "1 -1;2 -1;3 -1;4 "+pick(0,2)+";5 3;6 3";
            case "ct758-scan" -> number(3,9);
            case "ct759-bits" -> word("abcdefghijk",length());
            case "ct760-flip" -> "a "+word("abc",length())+" z";
            case "ct761-greedy" -> {
                int n=length();
                yield lines(line(values(n,0,20)),line(values(n,0,3)),pick(2,n),pick(1,3));
            }
            case "ct763-minima" -> {
                int[][] a=new int[pick(2,6)][pick(2,5)];
                for(int i=0;i<a.length;i++)a[i]=values(a[0].length,1,15);
                yield grid(a);
            }
            case "ct764-median" -> line(values(length(),-20,20));
            case "ct765-chain" -> {
                String[] a=new String[pick(2,5)];
                int n=pick(3,8);
                for(int i=0;i<a.length;i++) a[i]=word("abcd",n);
                yield String.join(" ",a);
            }
            case "ct762-flip" -> line(shuffle(IntStream.rangeClosed(1,length()).toArray()));
            case "ct769-queue" -> {
                int n=pick(2,6);
                yield lines(n, pick(2,6), "0 1;1 1","RD"+word("UDLR",length()));
            }
            case "ct770-first" -> line(values(length(),4,13));
            case "ct766-count" -> { int k=pick(1,6); yield "(".repeat(k)+"1"+")".repeat(k); }
            case "ct767-heap" -> lines(pick(1,3),"1 2;1 3;1 4;2 0;1 7;0 0;0 0");
            case "ct768-single" -> "1 0 3;2 0 8;3 1 "+pick(1,9)+";0 1 0;4 0 0;0 0 0";
            case "ct774-root" -> number(1,500);
            case "ct775-greedy" -> {
                String[] blocks={"a","A","2","aaa","BBBB","11111","!!","."};
                StringBuilder value=new StringBuilder();
                for(int i=0,n=pick(1,9);i<n;i++)value.append(blocks[pick(0,blocks.length-1)]);
                yield value.toString();
            }
            case "ct778-table" -> {
                int[] a=new int[length()];
                a[1]=1;
                for(int i=2;i<a.length;i++)a[i]=a[i-1]+pick(1,3);
                yield line(a);
            }
            case "ct780-skyline" -> lines(pick(2,7),pick(2,8));
            case "ct771-groups" -> line(values(length(),-2,2));
            case "ct772-max" -> line(shuffle(IntStream.rangeClosed(1,length()).toArray()));
            case "ct779-back" -> line(values(length(),0,3));
            case "ct773-lift" -> lines("-1 0 0 1 2 4",pick(1,5)+" 1;5 "+pick(1,5));
            case "ct776-lca" -> sample("lca");
            case "ct777-trie" -> "+ab +abc ?a. ?.. ?"+word("ab.",3)+" +b ?.b";
            case "ct781-runs" -> word("01",length());
            case "ct784-window" -> {
                int n=length();
                yield lines(word("abcdef",n),word("abcdef",n),pick(1,10));
            }
            case "ct786-back" -> lines(pick(1,12),pick(1,80));
            case "ct789-power" -> number(5,100);
            case "ct790-matrix" -> number(3,80);
            case "ct782-masks" -> {
                int m=pick(1,4);
                yield lines(m,pick(m,5));
            }
            case "ct785-fenwick" -> lines(pick(1,9)+word("0123456789",length()),pick(0,22));
            case "ct787-union" -> {
                String[] a={"Amy","Ami","John","Jon","An","Johns"};
                var pairs=new StringJoiner(" ");
                for(int j=pick(1,4);j>0;j--) pairs.add(a[pick(0,5)]+" "+a[pick(0,5)]);
                yield lines("Amy Ami John Jon",line(values(4,1,30)),pairs);
            }
            case "ct783-dense" -> "+a +b +c min max +a -c +"+word("abcd",2)+" min max";
            case "ct788-runs" -> { int v=pick(0,5); yield line(v,v-1,v+1,v-1,v,v,v+1); }
            case "ct791-two" -> lines(line(values(length(),-6,6)),pick(-4,8));
            case "ct792-bits" -> {
                int n=pick(3,10);
                yield lines(n,pick(1,1<<(n-1)));
            }
            case "ct793-suffix" -> line(values(length(),-1,1));
            case "ct799-delta" -> line(values(length(),-8,9));
            case "ct795-survival" -> {
                int n=pick(1,6);
                yield lines(n,pick(0,5),pick(0,n-1),pick(0,n-1));
            }
            case "ct796-subsets" -> {
                int n=pick(3,6);
                int[][] e = new int[pick(1,7)][2];
                for(int[] p:e) {p[0]=pick(1,n-1);p[1]=pick(p[0]+1,n);}
                yield lines(n,grid(e),pick(1,n));
            }
            case "ct798-flags" -> (pick(0,1)==0?"+":"-")+number(1,99)+"."+number(1,99)+(pick(0,1)==1?"e":"E-3");
            case "ct794-post" -> lines("1 2 3 4 5 6 7",line(distinct(2,1,7)));
            case "ct797-reverse" -> lines(word("abc1--XY",length()),pick(1,4));
            case "ct800-suffix" -> line(values(length(),0,1));
            default -> sample801(id);
        };
    }

    private String sample801(String id) {
        return switch (id) {
            case "ct807-pour" -> {
                int r=pick(1,7);
                yield lines(pick(1,64),r,pick(0,r));
            }
            case "ct808-merge" -> line(values(length(),0,8));
            case "ct802-counts" -> lines(word("ab",pick(1,6)),word("abc",length()));
            case "ct803-prefix" -> {
                var a=new StringJoiner(" ");
                for(int i=length();i>0;i--) a.add(pick(0,1)==0?word("ABcd",2):number(0,50));
                yield a.toString();
            }
            case "ct805-reverse" -> {
                int n=pick(2,6);
                int[][] e=new int[pick(1,6)][2];
                e[0][1]=n-1;
                for(int i=1;i<e.length;i++){e[i][0]=pick(0,n-1);e[i][1]=pick(0,n-1);}
                yield lines(n,grid(e),0,n-1);
            }
            case "ct801-bst-lca-split" -> sample("bst-lca-split");
            case "ct804-queue" -> tree("invert");
            case "ct806-balanced-tree" -> sample("balanced-tree");
            case "ct809-recursive" -> lines("5 2 8 1 3 7 9",pick(1,4),pick(5,8));
            case "ct810-tree-successor-up" -> lines("8 6 10 5 7 9 11",pick(5,11));
            case "ct812-undo" -> lines(word("abc",4)+pick(2,5)+"xy3",pick(1,25));
            case "ct813-dp" -> lines(word("abc",pick(7,12)),word("abc",pick(2,4)));
            case "ct816-prefix" -> {
                int x=pick(1,150);
                yield lines(x,x+pick(1,16));
            }
            case "ct814-mask" -> pick(0,1)==0?number(-30,300):String.valueOf(1<<pick(0,15)*2);
            case "ct817-last" -> lines(word("abcde",length()),pick(1,6));
            case "ct819-bfs" -> {
                int n=pick(3,6);
                int[][] e=new int[pick(n-1,n+2)][2];
                for(int i=1;i<n;i++) e[i-1]=new int[]{i,pick(0,i-1)};
                for(int i=n-1;i<e.length;i++) e[i]=values(2,0,n-1);
                yield lines(n,grid(e));
            }
            case "ct820-reroot" -> {
                int n=pick(3,9);
                int[][] e=new int[n-1][2];
                for(int i=1;i<n;i++) e[i-1]=new int[]{i,pick(0,i-1)};
                yield lines(n,grid(e));
            }
            case "ct811-backfill" -> line(values(length(), -5, 12));
            case "ct815-carry" -> lines(pick(1,9)+" "+line(values(pick(1,6),0,9)),pick(0,10000));
            case "ct818-ends" -> sample("two-sorted-ends");
            case "ct822-run" -> {
                int[][] a=new int[pick(2,6)][pick(2,6)];
                for(int[] row:a) for(int j=0;j<row.length;j++) row[j]=pick(0,2)==0?0:1;
                yield grid(a);
            }
            case "ct825-postfix" -> lines("(abc + "+pick(1,9)+") * (b - a) + b * abc","a",pick(-5,5));
            case "ct828-need" -> {
                int k=length();
                yield lines(pick(3,12),pick(0,15),line(values(k,1,4)),line(values(k,0,6)));
            }
            case "ct829-rolling" -> {
                int n=pick(2,6);
                int[][] a=new int[n][];
                for(int i=0;i<n;i++) a[i]=values(n,-9,9);
                yield grid(a);
            }
            case "ct823-bfs" -> {
                var words=new StringJoiner(" ");
                for(String t:List.of("aab","aba","baa","abb","bab","bba","bbb")) if(pick(0,4)!=0) words.add(t);
                yield lines("aaa","bbb",words.length()==0?"[]":words.toString());
            }
            case "ct824-queue" -> {
                int n=pick(2,5);
                var rows=new StringJoiner(" ");
                for(int i=0;i<n;i++)rows.add(word("EEEEM",n));
                yield lines(rows.toString(),line(pick(0,n-1),pick(0,n-1)));
            }
            case "ct827-union" -> {
                var terms=new StringJoiner(" ");
                for(int i=pick(2,7);i>0;i--)terms.add(word("abcd",1)+(pick(0,1)==0?"==":"!=")+word("abcd",1));
                yield terms.toString();
            }
            case "ct821-bits" -> Integer.toString(pick(1,14));
            case "ct826-post" -> tree("invert");
            case "ct830-greedy" -> line(values(pick(2,8),-3,7));
            case "ct835-key" -> line(values(length(),0,128));
            case "ct836-heap" -> {
                int n=pick(3,8);
                int[][] stations=new int[n][2];
                for(int i=0;i<n;i++) stations[i]=new int[]{(i+1)*5,pick(2,12)};
                yield lines((n+1)*5,pick(3,14),grid(stations));
            }
            case "ct831-copy" -> {
                int[][] a=new int[pick(1,5)][pick(1,6)];
                for(int i=0;i<a.length;i++) a[i]=values(a[i].length,-30,30);
                yield grid(a);
            }
            case "ct833-marks" -> {
                int[] a=values(length(),-6,6);
                for(int i=0;i<a.length;i++) if(a[i]==0)a[i]=1;
                yield line(a);
            }
            case "ct839-binary" -> {
                int n=pick(1,1000);
                yield lines(n,pick(1,n));
            }
            case "ct840-stops" -> {
                int n=pick(2,5);
                int[] l=values(n,2,5);
                yield lines(line(l),line(values(Arrays.stream(l).sum(),0,12)),pick(0,12),pick(0,12));
            }
            case "ct832-symmetric" -> sample("symmetric");
            case "ct834-queue" -> tree("invert");
            case "ct837-suffix" -> line(values(length(),1,16));
            case "ct838-two-single-xor" -> sample("two-single-xor");
            case "ct841-pair" -> number(2,15);
            case "ct846-search" -> lines(pick(5,60),pick(2,9),pick(2,9),pick(2,9));
            case "ct847-sort" -> line(values(length(),-12,20));
            case "ct849-mask" -> lines("a b c d",5,"a b","c","d",pick(0,1)==0?"a d":"b c",pick(0,1)==0?"b d":"a c d");
            case "ct843-parameters" -> {
                int[][] points=new int[4][2];
                for(int i=0;i<4;i++) points[i]=values(2,-6,6);
                yield grid(points);
            }
            case "ct844-buckets" -> lines(line(values(length(),-25,25)),pick(1,5),pick(0,8));
            case "ct850-offset" -> lines(pick(1,28),pick(1,12),pick(1971,2100));
            case "ct842-window" -> "1 1 2 -"+pick(298,301)+" 302 -302 -"+pick(590,610);
            case "ct845-cut" -> lines(word("abcde",8),pick(0,8));
            case "ct848-xor" -> Integer.toString(pick(1,50));
            default -> sample851(id);
        };
    }

    private String sample851(String id) {
        return switch (id) {
            case "ct851-sign" -> {
                int n=length();
                yield lines(line(values(n,-9,9)),line(values(n,-9,9)));
            }
            case "ct853-window" -> lines(line(values(length(),1,4)),pick(2,7));
            case "ct858-digits" -> number(5,200);
            case "ct859-diff" -> {
                int limit=pick(2,9);
                yield lines(line(values(2*pick(3,6),1,limit)),limit);
            }
            case "ct854-sign" -> lines(pick(-500,500),pick(-500,500));
            case "ct857-pointers" -> {
                int[][] a={{pick(1,5),10},{pick(20,23),30}};
                int[][] b={{pick(16,22),25},{pick(3,8),12}};
                yield lines(grid(a),grid(b),pick(1,6));
            }
            case "ct860-flow" -> {
                int n=pick(3,7);
                int[] a=values(n,0,15);
                if(pick(0,2)>0) a[0]+=n-Arrays.stream(a).sum()%n;
                yield line(a);
            }
            case "ct852-two-stack-queue" -> sample("two-stack-queue");
            case "ct855-stack" -> word("abAB",10);
            case "ct856-mid" -> lines("a - - b - c - - e",word("abcde",1));
            case "ct865-rise" -> line(values(length(),1,10));
            case "ct866-scan" -> {
                int n=pick(2,6);
                StringBuilder input=new StringBuilder(Integer.toString(n));
                for(int i=0;i<n;i++) input.append((char)10).append(line(sorted(pick(2,6),false)));
                yield input.toString();
            }
            case "ct870-week" -> {
                int n=pick(2,5);
                int[][] f=new int[n][n],d=new int[n][4];
                for(int i=0;i<n;i++) {
                    f[i]=values(n,0,1);
                    f[i][i]=0;
                    d[i]=values(4,0,7);
                }
                yield lines(grid(f),grid(d));
            }
            case "ct862-dijkstra" -> {
                int n=pick(2,5);
                int[][] a=new int[n][n];
                for(int i=0;i<n;i++)for(int j=0;j<n;j++)a[i][j]=pick(0,3)==0?1:0;
                a[0][0]=a[n-1][n-1]=0;
                yield lines(grid(a),line(n-1,n-1),line(0,0));
            }
            case "ct863-sum" -> {
                List<int[]> rows=new ArrayList<>();
                for(int i=pick(2,8);i>0;i--){
                    int m=pick(0,3), start=pick(0,4000);
                    rows.add(new int[]{m,i,0,start});
                    rows.add(new int[]{m,i,1,start+pick(1,2000)});
                }
                Collections.shuffle(rows,new Random(random.nextLong()));
                yield grid(rows.toArray(new int[0][]));
            }
            case "ct868-sparse" -> number(0,24);
            case "ct861-sort" -> line(values(2*pick(1,6),-8,12));
            case "ct864-jump" -> { int[] a=values(length(),-3,9); Arrays.sort(a); yield line(a); }
            case "ct867-match" -> lines("abbc","a".repeat(pick(1,3))+"b".repeat(pick(1,4))+"c");
            case "ct869-freq" -> line(values(length(),1,4));
            case "ct876-interval" -> word("abc",pick(1,4)).repeat(pick(2,5))+word("ab",pick(1,3));
            case "ct877-dp" -> {
                int n=pick(2,9);
                yield lines(n,n+pick(0,8),pick(0,n-1));
            }
            case "ct878-mask" -> lines(pick(4,8),pick(5,20));
            case "ct880-search" -> lines(line(values(length(),1,15)),pick(1,5));
            case "ct871-queue" -> lines(line(values(5,0,1)),line(values(5,1,45)),"0 2;2 1;1 4","0 1;0 2;2 4","0 3");
            case "ct874-queue" -> {
                int n=pick(2,6);
                int[][] a=new int[n][n];
                for(int i=0;i<n;i++)a[i]=values(n,1,2);
                yield lines(grid(a),pick(0,n-1),pick(0,n-1),pick(3,8));
            }
            case "ct879-prefix" -> grid(new int[][]{{0,pick(1,80)},{pick(1,120),pick(100,500)},{pick(125,255),pick(1,80)}});
            case "ct872-sort" -> line(values(3*pick(1,5),1,20));
            case "ct873-middle" -> "1 null 3 null 5 null "+pick(6,10);
            case "ct875-recursive" -> tree("invert");
            case "ct884-two" -> lines(line(values(length(),-6,8)),pick(1,12));
            case "ct881-carry" -> lines(pick(-300,300),pick(-300,300));
            case "ct882-rank" -> {
                var order = new StringBuilder("abcdefghijklmnopqrstuvwxyz");
                if(pick(0,1)==0) order.reverse();
                yield lines(word("abc",3)+" "+word("abc",3),order.toString());
            }
            case "ct885-rank" -> lines("2 1","Sales IT","Jim Tom Amy Anna Lee Pat Sam Bob Dan",line(values(9,1,8)),line(values(9,1,2)));
            case "ct890-queue" -> {
                int[][] edges=new int[pick(2,10)][2];
                for(int i=0;i<edges.length;i++)edges[i]=values(2,0,4);
                yield lines("http://x.io http://x.io/a http://y.io http://x.io/b http://x.io/c",grid(edges),pick(0,4));
            }
            case "ct883-map" -> lines("a b c a "+word("abc",1),"b d a b");
            case "ct886-count" -> lines("3 5 1 6 2 0 8","5 "+pick(0,4));
            case "ct887-switch" -> lines("3 5 1 6 2 0 8","5 "+pick(0,3));
            case "ct888-merge" -> lines("3 5 1 6 2 0 8","5 6 "+pick(0,3));
            case "ct889-post" -> "1 2 "+pick(1,8)+" null 3 4 null 5";
            case "ct895-remainder" -> number(3,500);
            case "ct897-tails" -> line(1,pick(2,8),pick(2,8),9,pick(3,7),pick(2,6),1);
            case "ct898-kmp" -> lines("a "+word("abc",3)+" "+word("ab",5)+"a "+word("bc",9));
            case "ct899-pair" -> lines(pick(6,160),pick(1,9));
            case "ct892-masks" -> {
                int n=pick(3,9);
                var p=new TreeSet<Integer>();
                for(int i=pick(2,11);i>0;i--)p.add(pick(0,10*n-1));
                int[][] seats=new int[p.size()][2];
                int i=0;
                for(int x:p)seats[i++]=new int[]{x/10+1,x%10+1};
                yield lines(n,grid(seats));
            }
            case "ct893-local" -> line(values(pick(4,10),1,7));
            case "ct894-index" -> lines("https://a.io/"+word("abcd",4)+" http://b.test/path https://x.test/"+word("ab",3),line(values(4,0,2)));
            case "ct896-length" -> lines(pick(1600,2400),pick(1,12));
            case "ct891-parity" -> word("abc012",pick(1,10));
            case "ct900-block" -> lines(word("aBZ012",pick(3,14)),pick(1,15));
            default -> sample901(id);
        };
    }

    private String sample901(String id) {
        return switch (id) {
            case "ct902-hash" -> line(distinct(length(),2,18));
            case "ct904-pairs" -> lines(pick(0,1)==0?"6"+word("01869",pick(1,5))+"9":number(0,999));
            case "ct906-heap" -> {
                int[][] a=new int[length()][2];
                for(int[] course:a) {
                    course[0]=pick(1,10);
                    course[1]=pick(4,28);
                }
                yield grid(a);
            }
            case "ct910-gcd" -> lines("AB".repeat(pick(1,5)),"AB".repeat(pick(1,5))+(pick(0,3)==0?"C":""));
            case "ct903-frontier" -> {
                int[][] e=new int[pick(5,10)][2];
                e[0]=new int[]{0,1};e[1]=new int[]{0,2};
                for(int i=2;i<e.length;i++)e[i]=values(2,0,4);
                yield lines("http://a.io http://a.io/a http://a.io/b http://a.io/c http://b.io",grid(e),0);
            }
            case "ct907-group" -> lines("1 2 3 1 2 3 1 2 3","A A A B B B C C C",line(values(9,0,20)));
            case "ct908-group" -> {
                var days=new StringJoiner(" ");
                for(int i=0;i<6;i++)days.add("2024-02-0"+pick(1,4));
                yield lines(days.toString(),"Hat Cap Hat T-Shirt Cap Bag");
            }
            case "ct901-mark" -> lines("abcd", "2 0", "cd "+word("ab",1), "xy "+word("xyz",3));
            case "ct905-hash" -> "0 0;1 0;0 1;"+pick(2,7)+" 2";
            case "ct909-binary" -> lines("0 0 1 1;4 2 5 2",line(values(6,1,6)));
            case "ct914-gcd" -> line(values(length(),2,24));
            case "ct916-index" -> lines(line(values(length(),1,12)),pick(2,12));
            case "ct919-length" -> {
                String pattern=word("ab",pick(2,6));
                String value=pattern.replace("a","xy").replace("b","zz");
                yield lines(pattern,value+(pick(0,2)==0?"q":""));
            }
            case "ct920-window" -> word("QWER",4*pick(1,5));
            case "ct915-gates" -> {
                int n=pick(2,5);
                int[][] a=new int[n][n];
                for(int i=0;i<n;i++)for(int j=0;j<n;j++)a[i][j]=pick(0,4)==0?-1:2147483647;
                a[0][0]=0;
                if(pick(0,1)==1)a[n-1][n-1]=0;
                yield grid(a);
            }
            case "ct917-adjacent" -> line(distinct(length(),-30,30));
            case "ct918-head" -> {
                int[] a=distinct(6,1,50);
                int[] b={a[3],a[4],a[5],a[0],a[1],a[2]};
                if(pick(0,1)==1)shuffle(b);
                yield lines(line(a),"3 1 2",line(b));
            }
            case "ct911-max" -> lines(line(values(pick(2,8),1,10)),pick(1,5));
            case "ct912-diff" -> "0 4;4 7;"+pick(1,3)+" 6;2 "+pick(4,8);
            case "ct913-key" -> line(values(length(),-2,4));
            case "ct923-superset" -> line(values(length(),0,31));
            case "ct924-skip" -> word("abc",pick(6,16));
            case "ct930-levels" -> lines(line(values(length(),1,12)),pick(1,6));
            case "ct922-binary" -> {
                int[] a=distinct(length(),-6,15); Arrays.sort(a); yield line(a);
            }
            case "ct925-cursor" -> lines("home","visit visit back visit back forward",word("abc",4)+" "+word("def",4)+" "+pick(1,3)+" news "+pick(1,3)+" 1");
            case "ct928-totals" -> {
                int t=pick(2,30);
                yield lines(3,grid(new int[][]{{0,1,0,0},{1,1,1,t},{2,0,1,0},{0,2,0,t},{1,2,1,t+pick(1,50)},{2,0,1,0}}));
            }
            case "ct921-mask" -> lines(word("abcd",8),"0 7 "+pick(0,2)+";2 5 0;1 4 1");
            case "ct926-mask" -> word("abc",2)+" "+word("cdef",3)+" "+word("fab",2)+" x";
            case "ct927-period" -> Integer.toString(pick(1,20));
            case "ct929-first" -> word("abcd",length());
            case "ct932-last" -> {
                int width=pick(3,8);
                int[][] books=new int[length()][2];
                for(int[] row:books){
                    row[0]=pick(1,width);
                    row[1]=pick(1,15);
                }
                yield lines(grid(books),width);
            }
            case "ct934-ends" -> line(values(length(),0,8));
            case "ct935-color" -> {
                int m=pick(3,6);
                int[][] c=new int[m][3];
                for(int i=0;i<m;i++) c[i]=values(3,1,15);
                yield lines(line(values(m,0,3)),grid(c),pick(1,m));
            }
            case "ct937-chain" -> line(distinct(length(),1,20));
            case "ct931-stream" -> line(values(length(),1,500));
            case "ct938-diff" -> {
                int n=length();
                int[][] updates=new int[pick(2,6)][3];
                for(int[] p:updates){p[0]=pick(0,n-1);p[1]=pick(p[0],n-1);p[2]=pick(-3,8);}
                yield lines(n,grid(updates));
            }
            case "ct939-pairs" -> number(1,22);
            case "ct933-round" -> lines(pick(1,80),pick(1,7));
            case "ct936-interval" -> "1 2 3 null "+pick(4,9);
            case "ct940-minimum" -> line(values(length(),-8,8));
            case "ct947-expire" -> {
                int n=length();
                yield lines(line(values(n,0,1)),pick(1,n));
            }
            case "ct948-contrib" -> line(values(length(),1,12));
            case "ct942-reverse" -> {
                int n=pick(2,5);
                int[][] a=new int[n][n],hits=new int[pick(1,6)][2];
                for(int i=0;i<n;i++)for(int j=0;j<n;j++)a[i][j]=pick(0,3)==0?0:1;
                for(int i=0;i<hits.length;i++)hits[i]=values(2,0,n-1);
                yield lines(grid(a),grid(hits));
            }
            case "ct944-kruskal" -> {
                int n=pick(3,6);
                int[][] e=new int[pick(n,9)][3];
                for(int i=1;i<n;i++)e[i-1]=new int[]{i,pick(0,i-1),pick(1,5)};
                for(int i=n-1;i<e.length;i++){
                    int x=pick(0,n-1);
                    e[i]=new int[]{x,(x+pick(1,n-1))%n,pick(1,5)};
                }
                yield lines(n,grid(e));
            }
            case "ct945-union" -> {
                int n=pick(4,8);
                var edges=new StringJoiner(";");
                edges.add("0 1");
                for(int i=2;i<n;i++)for(int j=0;j<i;j++)if(pick(0,2)==0)edges.add(i+" "+j);
                yield lines(n,edges.toString());
            }
            case "ct946-minimax" -> {
                int n=pick(2,5);
                int[] a=IntStream.range(0,n*n).toArray();
                shuffle(a);
                int[][] h=new int[n][];
                for(int i=0;i<n;i++)h[i]=Arrays.copyOfRange(a,i*n,i*n+n);
                yield grid(h);
            }
            case "ct941-vertical" -> word("abc",4)+" "+word("abc",4)+" "+word("abc",4);
            case "ct943-dsu" -> lines(word("abcd",6),"0 4;1 5;2 4;0 "+pick(0,5));
            case "ct949-count" -> "0 1;0 "+pick(2,6)+";1 5;0 1;1 2;1 "+pick(2,10);
            case "ct950-prefix" -> lines(line(values(6,1,16)),"0 4;1 3;2 2;1 5");
            default -> sample951(id);
        };
    }

    private String sample951(String id) {
        return switch (id) {
            case "ct952-permutation" -> number(20,10000);
            case "ct953-prefix" -> {
                int n=length();
                yield lines(line(values(n,0,15)),pick(1,n));
            }
            case "ct960-budget" -> {
                int n=pick(3,7);
                yield lines(line(distinct(n,1,12)),pick(0,n-1),pick(0,n-1),pick(3,15));
            }
            case "ct954-window" -> {
                int[][] points=new int[length()][2];
                for(int i=0;i<points.length;i++)points[i]=values(2,0,9);
                yield lines(grid(points),pick(0,359),line(pick(0,9),pick(0,9)));
            }
            case "ct957-subset" -> {
                var words=new StringJoiner(" ");
                for(int i=0;i<8;i++)words.add(word("abcdefgh",pick(4,8)));
                yield lines(words.toString(),"abcdefg bcdefgh gabcdef");
            }
            case "ct958-ordered" -> {
                int n=pick(1,5),m=pick(1,5);
                int[][] a=new int[m][n];
                for(int i=0;i<m;i++)a[i]=values(n,-6,8);
                yield lines(grid(a),pick(-4,15));
            }
            case "ct959-heap" -> line(values(length(),1,50));
            case "ct951-prefix" -> line(values(length(),1,5));
            case "ct955-slide" -> lines(line(values(8,0,10)),line(values(8,0,1)),pick(1,8));
            case "ct956-hull" -> lines(line(values(8,-10,15)),pick(1,8));
            case "ct961-grid" -> {
                int m=pick(1,6),n=pick(1,6);
                yield lines(m,n,pick(1,8),pick(0,m-1),pick(0,n-1));
            }
            case "ct962-two" -> grid(new int[][]{values(3,-5,9),values(3,-5,9),values(3,-5,9)});
            case "ct964-length" -> lines(line(values(9,1,7)),pick(3,20));
            case "ct965-cycle" -> number(2,20);
            case "ct963-table" -> {
                int n=pick(2,5);
                var rows=new StringJoiner(" ");
                for(int i=0;i<n;i++){
                    var row=new StringBuilder(word("111223X",n));
                    if(i==0)row.setCharAt(0,'E');
                    if(i==n-1)row.setCharAt(n-1,'S');
                    rows.add(row);
                }
                yield rows.toString();
            }
            case "ct968-count" -> {
                int n=length();
                int[] a=IntStream.rangeClosed(1,n).toArray();
                shuffle(a);a[0]=a[1];yield line(a);
            }
            case "ct969-heap" -> lines(pick(1,6),pick(0,7),line(values(6,0,10)),line(values(6,0,12)));
            case "ct966-span" -> word("ABCDE",length());
            case "ct967-double" -> { String s=word("abc",8); int k=pick(0,7); yield lines(s,s.substring(k)+s.substring(0,k)); }
            case "ct970-bst-morris" -> sample("valid-bst");
            case "ct973-prefix" -> lines(grid(new int[][]{values(4,0,6),values(4,0,6),values(4,0,6)}),pick(0,24));
            case "ct976-delta" -> grid(new int[][]{values(2,1,80),values(2,1,80),values(2,1,80),values(2,1,80)});
            case "ct977-built" -> lines("a b ab ba abc bac " + word("abc",pick(2,4)));
            case "ct972-window" -> lines("7 3 2 1 8", "Kim Ben Doug Lee Mary", line(values(5,100,450)), "2 4 1 5 3");
            case "ct975-queue" -> lines("8 1 3 6 2 4",line(values(6,-50,80)),"0 8 8 1 1 3",pick(0,1)==0?8:1);
            case "ct979-adjacent" -> {
                int[] a=IntStream.rangeClosed(1,5).toArray();
                shuffle(a);
                yield lines(line(a),"3 3",line(a[0],a[1],a[2],a[pick(1,2)],a[3],a[4]));
            }
            case "ct980-union" -> {
                int n=pick(3,7);
                int[][] e=new int[n][2];
                for(int i=1;i<n;i++)e[i-1]=new int[]{i,i+1};
                e[n-1]=new int[]{1,pick(3,n)};
                Collections.shuffle(Arrays.asList(e),new Random(random.nextLong()));
                yield grid(e);
            }
            case "ct971-stable" -> "d1 5;a "+word("ab",2)+";b aa;d2 "+pick(1,9)+";c ab";
            case "ct974-cursor" -> lines("0 1 "+pick(2,5)+" 8",-2,10);
            case "ct978-children" -> sample("nary-codec-depth");
            case "ct982-ends" -> word("01",length());
            case "ct989-groups" -> lines(line(values(6,1,6)),pick(2,3));
            case "ct990-right" -> {
                int[][] a = new int[5][2];
                for (int[] row : a) { row[0] = pick(0,8); row[1] = pick(row[0]+1,10); }
                yield grid(a);
            }
            case "ct981-union" -> {
                var words=new StringJoiner(" ");
                for(int i=length();i>0;i--){
                    int[] a={0,1,2,3};shuffle(a);
                    var s=new StringBuilder();
                    for(int x:a)s.append((char)('a'+x));
                    words.add(s.toString());
                }
                yield words.toString();
            }
            case "ct986-heads" -> lines(word("X.",5)+" ..... "+word("X.",5)+" ..... "+word("X.",5));
            case "ct988-sum" -> {
                int n=length(),gap=pick(1,n-1),start=pick(-15,30),d=pick(-6,6);
                int[] a=new int[n];
                for(int i=0;i<n;i++)a[i]=start+d*(i<gap?i:i+1);
                yield line(a);
            }
            case "ct983-recursive" -> "4(2("+pick(-9,9)+")(1))(6(5))";
            case "ct984-sort" -> lines(line(values(length(),-7,7)),pick(1,9));
            case "ct985-mask" -> lines("aba abc cbb",word("abc",3)+" aba ab cba");
            case "ct987-adjacent" -> "10 20;"+pick(1,9)+" 10;"+pick(10,22)+" 25;20 24";
            case "ct992-dp" -> {
                var coins = new StringJoiner(" ");
                for (int i=0;i<6;++i) coins.add(Double.toString(pick(0,4)/4.0));
                yield lines(coins.toString(),pick(0,6));
            }
            case "ct995-pair" -> {
                int[][] a = new int[][]{values(4,-1,1),values(4,-1,1),values(4,-1,1),values(4,-1,1) };
                a[0][0]=a[3][3]=1;
                yield grid(a);
            }
            case "ct996-ends" -> lines(pick(2,8),pick(1,5));
            case "ct999-reverse" -> grid(new int[][]{values(4,-8,8),values(4,-8,8),values(4,-8,8)});
            case "ct991-pairs" -> line(values(length(), 1, 90));
            case "ct993-union" -> {
                int n = pick(2, 6);
                int[] ids = distinct(n, 1, 20);
                int[][] games = new int[pick(2, 9)][4];
                for (int[] g : games) {
                    int i = pick(0, n - 1);
                    g[0] = ids[i];
                    g[1] = ids[(i + pick(1, n - 1)) % n];
                    g[2] = pick(0, 5);
                    g[3] = pick(0, 5);
                }
                yield lines(line(ids), String.join(" ", Arrays.copyOf(new String[]{"Lions","Reds","Fox","Blue","Sun","Go"}, n)), grid(games));
            }
            case "ct994-bits" -> {
                int[][] a = new int[pick(2, 5)][pick(2, 5)];
                for (int[] row : a) for (int i = 0; i < row.length; i++) row[i] = pick(0, 1);
                yield grid(a);
            }
            case "ct997-choose" -> { String a=word("abc",3); yield a+a+word("xyz",1); }
            case "ct998-angles" -> lines(pick(1,12),pick(0,59));
            case "ct1000-count" -> lines("3 1 2 "+line(values(5,0,7)),"3 1 2");
            default -> sample1001(id);
        };
    }

    private String sample1001(String id) {
        return switch (id) {
            case "ct1001-cycle" -> lines(word("ab",pick(2,5)),pick(3,20),word("ab",pick(1,3)),pick(1,4));
            case "ct1006-cash" -> {
                int[] a=values(8,0,3);
                for(int i=0;i<a.length;i++) a[i]=a[i]<2 ? 5 : a[i]==2 ? 10 : 20;
                yield line(a);
            }
            case "ct1007-stack" -> line(values(length(),0,12));
            case "ct1002-floyd" -> {
                int n=pick(3,7);
                int[][] edges=new int[pick(2,9)][2], queries=new int[5][2];
                for(int[] edge : edges){
                    edge[0]=pick(0,n-2);
                    edge[1]=pick(edge[0]+1,n-1);
                }
                for(int[] q : queries){
                    q[0]=pick(0,n-1);
                    q[1]=(q[0]+pick(1,n-1))%n;
                }
                yield lines(n,grid(edges),grid(queries));
            }
            case "ct1003-layers" -> {
                int n=pick(3,6);
                int[][] edges=new int[pick(3,6)][2];
                int[] codes=distinct(edges.length,0,n*(n-1)-1);
                for(int i=0;i<edges.length;i++) {
                    edges[i][0]=codes[i]/(n-1);
                    edges[i][1]=(edges[i][0]+1+codes[i]%(n-1))%n;
                }
                yield lines(n,grid(edges),pick(1,5));
            }
            case "ct1004-bfs" -> {
                int n=pick(4,8);
                int[][] a=new int[length()][2];
                for(int[] p:a){p[0]=pick(0,n-1);p[1]=pick(0,n-1);}
                yield lines(n,grid(a),pick(0,n-1),pick(0,n-1));
            }
            case "ct1005-union" -> {
                int n=length();
                yield lines(word("abcdefghi",n),word("abcdefghi",n),word("abcdefghijk",n+2));
            }
            case "ct1008-dfs" -> line(values(length(),0,1));
            case "ct1009-path" -> line(values(length(),0,6));
            case "ct1010-prefix" -> { int lo=pick(0,40); yield lines(lo,lo+pick(0,60)); }
            case "ct1013-need" -> {
                int[] a = values(length(),0,5);
                Arrays.sort(a);
                yield line(a);
            }
            case "ct1018-dp" -> {
                int[] a=new int[7], b=new int[7];
                for(int i=0;i<a.length;++i){
                    a[i]=2*i; b[i]=2*i+3;
                    if(pick(0,1)==1){ int z=a[i]; a[i]=b[i]; b[i]=z; }
                }
                yield lines(line(a),line(b));
            }
            case "ct1020-factor" -> number(2,40);
            case "ct1012-condition" -> {
                int cap = pick(1, 4), size = 0;
                var steps = new StringJoiner(";");
                for (int i = 0; i < 8; i++) {
                    int t = pick(0, 2);
                    if (t == 0) {
                        steps.add("0 " + pick(-9, 9));
                        if (size == cap) steps.add("1 0");
                        else size++;
                    } else if (t == 1) {
                        steps.add("1 0");
                        if (size == 0) steps.add("0 " + pick(-9, 9));
                        else size--;
                    } else steps.add("2 0");
                }
                yield lines(cap, steps.toString());
            }
            case "ct1014-cycle" -> lines(line(values(8, 0, 1)), pick(1, 1000000000));
            case "ct1019-deque" -> {
                int[][] gridMap = new int[pick(2, 5)][pick(2, 5)];
                for (int[] row : gridMap) for (int i = 0; i < row.length; i++) row[i] = pick(1, 4);
                yield grid(gridMap);
            }
            case "ct1011-streak" -> { int[] a=values(3,1,8); String b=line(a); yield lines(b+" "+b+" "+line(values(3,1,8)),3,pick(2,3)); }
            case "ct1015-min-stack-delta" -> sample("min-stack");
            case "ct1016-append" -> lines("X "+word("ab ",6)+"____",8);
            case "ct1017-stack" -> "["+pick(-99,90)+",["+pick(-90,90)+",[]],"+pick(1,9)+"]";
            case "ct1022-split" -> Integer.toString(2*pick(1,9));
            case "ct1025-suffix" -> lines(line(values(length(),0,4)),pick(1,3));
            case "ct1027-edges" -> word("abcd",length());
            case "ct1024-lower" -> {
                int[] starts=distinct(length(),-9,9);
                yield grid(Arrays.stream(starts).mapToObj(x -> new int[]{x,x+pick(0,6)}).toArray(int[][]::new));
            }
            case "ct1026-prim" -> {
                int[] codes=distinct(pick(3,7),0,120);
                yield grid(Arrays.stream(codes).mapToObj(x -> new int[]{x/11-5,x%11-5}).toArray(int[][]::new));
            }
            case "ct1029-count" -> lines(pick(3,120),pick(2,20),pick(2,20));
            case "ct1021-remaining" -> lines(line(values(length(),-8,8)),pick(-4,14));
            case "ct1023-sizes" -> lines("1 2 3 4 5 6 7",pick(1,7));
            case "ct1028-ceil" -> lines(line(values(length(),1,8)),pick(1,8));
            case "ct1030-set" -> lines("-1 -1 -1 null -1 -1",line(values(length(),0,8)));
            case "ct1036-prefix" -> lines(line(values(5,-4,4)),line(values(4,-5,5)));
            case "ct1039-prefix" -> {
                int[] a=values(length(),1,12);
                Arrays.sort(a);
                yield line(a);
            }
            case "ct1040-prefix" -> {
                int[] a=IntStream.range(0,length()).toArray();
                int j=pick(1,a.length-1);
                a[0]=j; a[j]=0;
                yield line(a);
            }
            case "ct1031-binary" -> {int n=pick(10,1000);yield lines(n,pick(1,n));}
            case "ct1033-ends" -> word("abCD3!-#_6",length());
            case "ct1037-minimax" -> {
                String[] ws=new String[length()];
                for(int i=0;i<ws.length;i++)ws[i]=(char)('a'+i)+word("abcd",5);
                yield lines(String.join(" ",ws),ws[pick(0,ws.length-1)],pick(10,30));
            }
            case "ct1038-cursor" -> {
                String[] opts={"abc","abc","abc(1)","b","b(2)","b"};
                var result=new StringJoiner(" ");
                for(int i=0;i<9;i++) result.add(opts[pick(0,opts.length-1)]);
                yield result.toString();
            }
            case "ct1032-sorted-bst" -> sample("sorted-bst");
            case "ct1034-queue" -> lines("-1 0 0 1 2",line(pick(0,9),pick(0,9),pick(0,9),0,0));
            case "ct1035-root" -> Integer.toString(pick(1,100000));
            case "ct1043-ends" -> lines(line(sorted(length(),false)),pick(-3,3),pick(-5,5),pick(-3,3));
            case "ct1044-greedy" -> {
                var q=new StringJoiner(" ");
                for(int i=0;i<5;i++) q.add("0."+pick(100,999));
                yield lines(q.toString(),pick(0,5));
            }
            case "ct1047-pairs" -> {
                var q=new StringJoiner(" ");
                for(int i=0;i<4;i++) q.add(word("abc",5));
                yield q.toString();
            }
            case "ct1048-hash" -> lines(line(values(length(),-3,4)),pick(-2,2));
            case "ct1042-scale" -> {
                int[] a=distinct(pick(3,8),0,40);
                Arrays.sort(a);
                yield lines(line(a),pick(1,10));
            }
            case "ct1046-small" -> {
                int[] a=values(8,-5,5);
                if(pick(0,1)==1)for(int i=1;i<a.length;i+=2)a[i]=2*a[i-1];
                shuffle(a);
                yield line(a);
            }
            case "ct1050-min" -> {
                int n=length();
                var mail=new StringJoiner(" ");
                for(int i=0;i<n;i++)mail.add(word("abc",1)+"@example.com");
                yield lines(line(distinct(n,1,30)),mail.toString());
            }
            case "ct1041-balance" -> { int x=pick(0,3); yield line(x,3-x,0); }
            case "ct1045-turn" -> lines(line(values(length(),1,8)),line(values(length(),1,8)));
            case "ct1049-level" -> lines("1 2 3 4 5 6 7",4,pick(1,3)+4);
            default -> sample1051(id);
        };
    }

    private String sample1051(String id) {
        return switch (id) {
            case "ct1051-head" -> number(2,100);
            case "ct1054-mask" -> word("01234",length());
            case "ct1058-frames" -> "{"+word("abc",2)+",a}{b,{c,"+word("ab",2)+"}}";
            case "ct1053-join" -> {
                int n=length();
                String days=Arrays.stream(distinct(n,0,11)).mapToObj(i -> java.time.LocalDate.of(2024,2,24).plusDays(i).toString()).collect(Collectors.joining(" "));
                yield lines(line(distinct(n,1,30)),days,line(values(n,-8,10)));
            }
            case "ct1055-dense" -> line(IntStream.range(0,length()).map(i -> pick(1,8)*25).toArray());
            case "ct1056-offset" -> lines(line(values(length(),1,9)),pick(1,6));
            case "ct1060-plant" -> {
                int[] bed=new int[length()];
                for(int i=0;i<bed.length;i++)if(i==0||bed[i-1]==0)bed[i]=pick(0,2)==0?1:0;
                yield lines(line(bed),pick(0,4));
            }
            case "ct1052-starts" -> "a"+word("ab . ",length())+"z";
            case "ct1057-index" -> lines("3 1 2 4","Sam Joe Bob Amy",line(values(4,1,8)),"0 3 3 2");
            case "ct1059-rotate" -> line(4,2,6,1,3,5,pick(7,12));
            case "ct1061-scan" -> line(values(length(),-6,10));
            case "ct1065-turn" -> line(values(length(),1,10));
            case "ct1066-pieces" -> "a b ab ba aba "+word("ab",pick(4,6));
            case "ct1069-freq" -> lines(line(values(8,0,1)),pick(0,4));
            case "ct1063-bit" -> {
                int h=pick(2,5),w=pick(2,5);
                int[][] a=new int[h][w];
                for(int i=0;i<h;i++)a[i]=values(w,-6,9);
                int r=pick(0,h-1),c=pick(0,w-1);
                yield lines(grid(a),grid(new int[][]{{1,0,0,h-1,w-1},{0,r,c,pick(-8,8),0},{1,r,c,h-1,w-1},{1,0,0,h-1,w-1}}));
            }
            case "ct1067-xor" -> {
                String s=word("abcde",length());
                StringBuilder t=new StringBuilder(s+word("abcdef",1));
                for(int i=t.length()-1;i>0;i--){
                    int j=pick(0,i);
                    char x=t.charAt(i); t.setCharAt(i,t.charAt(j)); t.setCharAt(j,x);
                }
                yield lines(s,t.toString());
            }
            case "ct1068-scan" -> {
                int[] a=distinct(length(),-7,7);
                Arrays.sort(a);
                yield line(a);
            }
            case "ct1062-prune" -> lines("4 2 6 1 3 5 7",pick(1,4),pick(4,8));
            case "ct1064-restore" -> line(values(6,-4,5))+" peek pop peek empty";
            case "ct1070-streams" -> lines("2 1 4","5 3 8",pick(1,12));
            case "ct1072-reserve" -> {
                int[][] a=new int[5][2];
                for(int[] task:a){task[0]=pick(1,6); task[1]=task[0]+pick(0,8);}
                yield grid(a);
            }
            case "ct1074-parity" -> line(values(length(),1,10));
            case "ct1079-suffix" -> line(values(length(),0,6));
            case "ct1073-stable" -> {
                StringBuilder sentence = new StringBuilder(word("abcde",pick(1,7)));
                sentence.setCharAt(0, Character.toUpperCase(sentence.charAt(0)));
                for(int i=0;i<5;i++)sentence.append(' ').append(word("abcde",pick(1,7)));
                yield sentence.toString();
            }
            case "ct1075-gaps" -> {
                int[] a=values(length(),0,1);
                a[0]=1; a[1]=0; shuffle(a);
                yield line(a);
            }
            case "ct1080-offset" -> {
                int n=pick(2,5);
                int[][] a=new int[n][n], b=new int[n][n];
                for(int i=0;i<n;i++){a[i]=values(n,0,1);b[i]=values(n,0,1);}
                yield lines(grid(a),grid(b));
            }
            case "ct1071-lookup" -> lines("23","ad be cf "+word("abcdef",2));
            case "ct1076-delta" -> "abc="+pick(1,20)+" ab ab="+pick(1,20)+" a abc=1 a";
            case "ct1077-root" -> {
                int n=pick(2,12);
                int[] labels=new int[n],left=new int[n],right=new int[n];
                for(int i=0;i<n;i++){ labels[i]=i; left[i]=right[i]=-1; }
                shuffle(labels);
                for(int i=1;i<n;i++) {
                    int parent=labels[(i-1)/2];
                    if((i&1)==1) left[parent]=labels[i]; else right[parent]=labels[i];
                }
                int last=labels[n-1];
                switch(pick(0,5)) {
                    case 0 -> left[last]=labels[0];     // 闭环
                    case 1 -> left[last]=last;          // 自环
                    case 2 -> left[labels[0]]=-1;       // 断开一条边
                    case 3 -> right[last]=labels[1];    // 两个入边
                }
                yield lines(line(left),line(right));
            }
            case "ct1078-min-stack-delta" -> sample("min-stack");
            case "ct1081-cut" -> word("abc",3)+" "+word("xyz",3)+" "+word("abc",2);
            case "ct1087-stack" -> grid(new int[][]{values(4,0,1),values(4,0,1),values(4,0,1)});
            case "ct1089-sort" -> word("abcd",pick(6,12));
            case "ct1085-binary" -> {int n=length();yield lines(line(distinct(n,1,60)),pick(2,n));}
            case "ct1086-pairs" -> grid(Arrays.stream(distinct(length(),0,224)).mapToObj(k->new int[]{k/15-7,k%15-7}).toArray(int[][]::new));
            case "ct1088-rays" -> {
                int[] a=distinct(12,0,63);
                int[][] p=new int[11][2];
                for(int i=0;i<11;i++)p[i]=new int[]{a[i]/8,a[i]%8};
                yield lines(grid(p),line(a[11]/8,a[11]%8));
            }
            case "ct1090-remap" -> {
                int n=pick(5,16),b=pick(1,n-1);
                yield lines(n,line(distinct(b,0,n-1)),line(values(8,0,n-b-1)));
            }
            case "ct1082-bucket" -> {
                int[] sizes=new int[pick(1,20)];
                for (int i=0;i<sizes.length;) {
                    int size=pick(1,Math.min(6,sizes.length-i));
                    Arrays.fill(sizes,i,i+size,size);
                    i+=size;
                }
                yield line(shuffle(sizes));
            }
            case "ct1083-mirror" -> Integer.toString(pick(1,128));
            case "ct1084-delta" -> lines(line(values(5,1900,1980)),line(values(5,1980,2000)));
            case "ct1092-cross" -> grid(new int[][]{{0,0},{1,1},{2,pick(1,3)}});
            case "ct1094-swap" -> {
                int[] a=IntStream.rangeClosed(1,length()).toArray();
                shuffle(a);
                yield line(a);
            }
            case "ct1097-stack" -> pick(0,1)==0 ? word("abc",6) : "a"+"abc".repeat(pick(1,3))+"bc";
            case "ct1091-heap" -> {
                int[][] a=new int[length()][3];for(int[] row:a){row[0]=pick(0,14);row[1]=row[0]+pick(1,7);row[2]=pick(1,10);}
                yield grid(a);
            }
            case "ct1093-index" -> {
                int[][] a={values(4,-8,8),values(4,-8,8),values(4,-8,8)};
                yield lines(grid(a),4,3);
            }
            case "ct1095-delete-linked-copy" -> {
                int[] list=distinct(pick(3,14),-27,27);
                yield lines(line(list),list[pick(1,list.length-2)]);
            }
            case "ct1096-bound" -> lines("4 2 6 1 3 5 7",pick(1,7));
            case "ct1098-map" -> "/a="+pick(1,9)+" /a/b=2 /a /a/b /c";
            case "ct1099-prefix" -> lines("a ab c","abc "+word("abc",5));
            default -> sample1101(id);
        };
    }

    private String sample1101(String id) {
        return switch (id) {
            case "ct1101-parity" -> number(3,14);
            case "ct1102-sides" -> lines(line(values(10,1,9)),pick(1,3));
            case "ct1104-slide" -> lines(word("aeibcd",9),pick(1,6));
            case "ct1109-end" -> {
                int[][] a = new int[6][2];
                for(int[] p:a){p[0]=pick(-5,8);p[1]=p[0]+pick(1,5);}
                yield grid(a);
            }
            case "ct1103-paths" -> {
                String[] words={"aab","aba","baa","bba","bab","abb","bbb"};
                var chosen = new StringJoiner(" ");
                for(String w:words)if(w.equals("bbb")||pick(0,3)>0)chosen.add(w);
                yield lines("aaa","bbb",chosen.toString());
            }
            case "ct1106-states" -> {int d=pick(1,18);yield lines(pick(1,300),d,pick(d,100));}
            case "ct1108-median" -> {
                int[][] a=new int[pick(2,5)][pick(2,5)];
                for(int i=0;i<a.length;i++)a[i]=values(a[i].length,0,1);
                a[0][0]=1;yield grid(a);
            }
            case "ct1110-bfs" -> {
                String a=word("abcd",7);
                int[] order={0,1,2,3,4,5,6};shuffle(order);
                var b=new StringBuilder();for(int i:order)b.append(a.charAt(i));
                yield lines(a,b.toString());
            }
            case "ct1105-pair" -> lines(word("LRX",5),word("LRX",5));
            case "ct1107-count" -> lines(word("xy",6),word("xy",6));
            case "ct1111-first" -> {
                String h=word("abc",pick(1,5));
                yield h + new StringBuilder(h).reverse().toString();
            }
            case "ct1113-leading" -> grid(new int[][]{values(4,0,1),values(4,0,1),values(4,0,1)});
            case "ct1115-scan" -> line(values(length(),0,9));
            case "ct1117-heap" -> line(values(length(),1,30));
            case "ct1118-rays" -> {
                String[] rows=new String[8]; int r=pick(0,7);
                for(int i=0;i<8;i++)rows[i]=word(".....pB",8);
                var row=new StringBuilder(rows[r]);row.setCharAt(pick(0,7),'R');rows[r]=row.toString();
                yield String.join(" ",rows);
            }
            case "ct1120-group" -> {
                int[] ids=distinct(9,1,25),boss=new int[9];
                for(int i=1;i<9;i++)boss[i]=pick(0,2)==0?0:ids[0];
                yield lines(line(ids),"Ann Bo Cara Dean Ed Faye Guy Han Ian","X Y Y Z Y X Z Y X",line(boss));
            }
            case "ct1112-rotate" -> line(4,2,6,1,3,5,pick(7,12));
            case "ct1114-rolling" -> word("abc",length());
            case "ct1116-reverse" -> lines(word("a#b",6),word("a#b",5));
            case "ct1119-slots" -> line(distinct(length(),1,45));
            case "ct1123-merge" -> line(values(length(),-9,9));
            case "ct1125-ones" -> line(values(9,0,1));
            case "ct1126-greedy" -> lines(pick(1,6),pick(0,5),pick(1,6));
            case "ct1127-bfs" -> {
                int n=length();int[] a=values(n,0,n-1);
                a[pick(0,n-1)]=0;yield lines(line(a),pick(0,n-1));
            }
            case "ct1128-binary" -> {int x=pick(1,46340);yield Integer.toString(x*x + pick(0,1));}
            case "ct1130-augment" -> {
                int h=pick(2,5),w=pick(2,5);
                int[] cells=distinct(pick(1,h*w/2),0,h*w-1);
                yield lines(h,w,grid(Arrays.stream(cells).mapToObj(i->new int[]{i/w,i%w}).toArray(int[][]::new)));
            }
            case "ct1121-merge" -> "1 2 "+pick(3,20)+";1 1 1;3 1 2;2 1 0;4 1 2;2 1 0";
            case "ct1122-stack" -> line(values(length(),1,10));
            case "ct1124-shift" -> word("AB",pick(1,10));
            case "ct1129-stacks" -> lines(pick(0,3),"1 4;1 5;1 6;3 0;2 0;3 0");
            case "ct1133-positions" -> lines("abc"+word("abc",4),word("abc",4));
            case "ct1137-root" -> number(10,100000);
            case "ct1140-digits" -> {
                int a=pick(1,180);
                yield lines(a,a+pick(5,30));
            }
            case "ct1131-kruskal" -> {
                int n=pick(3,7);int[][] pipes=new int[n+2][3];
                for(int[] p:pipes){p[0]=pick(1,n);p[1]=(p[0]-1+pick(1,n-1))%n+1;p[2]=pick(0,10);}
                yield lines(n,line(values(n,0,9)),grid(pipes));
            }
            case "ct1135-degree" -> {
                int n=pick(4,8);
                var pairs=new ArrayList<int[]>();
                for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)if(pick(0,1)==1||i+j==1)pairs.add(new int[]{i,j});
                yield lines(n,grid(pairs.toArray(int[][]::new)));
            }
            case "ct1138-intersect" -> {
                int m=pick(4,15),n=pick(4,15);
                int[][] ops=new int[pick(1,5)][2];
                for(int[] p:ops){p[0]=pick(1,m);p[1]=pick(1,n);}
                yield lines(m,n,grid(ops));
            }
            case "ct1139-swap" -> {
                int[] seats=IntStream.range(0,pick(2,7)*2).toArray();
                shuffle(seats);yield line(seats);
            }
            case "ct1132-aggregate" -> lines("River Star","Ben Amy","1 1 "+pick(1,5)+" 20200229;2 2 "+pick(1,5)+" 20200201");
            case "ct1134-hash" -> { int n=length(); yield lines(line(values(n,-1,1)),line(values(n,-1,1))); }
            case "ct1142-prefix" -> {
                int n=pick(2,7);
                yield lines(n,pick(2,8),pick(1,n));
            }
            case "ct1144-pivot" -> line(values(length(),1,12));
            case "ct1149-rain" -> line(values(length(),0,10));
            case "ct1141-min" -> {
                int n=length(); int[] t=values(n,0,4); t[0]=0; t[1]=0;
                String dates=IntStream.range(0,n).mapToObj(i->java.time.LocalDate.of(2019,3,21).plusDays(pick(0,110)).toString()).collect(Collectors.joining(" "));
                yield lines(line(values(n,1,4)),line(t),dates);
            }
            case "ct1146-segments" -> {
                int n=pick(3,6);
                var rows=new StringJoiner(" ");
                for(int i=0;i<4;i++)rows.add(word("00EEW",n));
                yield rows.toString();
            }
            case "ct1150-window" -> {
                int n=length();var names=new StringJoiner(" ");
                for(int i=0;i<n;i++)names.add(word("ABC",1));
                yield lines(line(distinct(n,1,30)),names.toString(),line(values(n,1,6)));
            }
            case "ct1143-decode" -> line(values(length(),0,1))+" 0";
            case "ct1145-index" -> "mkdir:/a/b add:/a/f:"+word("abc",3)+" ls:/a read:/a/f";
            case "ct1147-post" -> line(values(length(),1,6));
            case "ct1148-content" -> "a x.txt(abc) y.txt(k);b a.txt("+word("ab",3)+") z.txt(abc)";
            default -> sample1151(id);
        };
    }

    private String sample1151(String id) {
        return switch (id) {
            case "ct1153-prefix" -> lines(grid(new int[][]{values(4,1,8),values(4,1,8),values(4,1,8)}),pick(1,3));
            case "ct1156-difference" -> line(values(length(),1,10));
            case "ct1158-greedy" -> pick(0,1)==0 ? "ab"+word("abc",4)+"ab" : word("abc",length());
            case "ct1157-dp" -> {
                int[][] a=new int[pick(2,6)][pick(2,6)];
                for(int i=0;i<a.length;i++)a[i]=values(a[i].length,0,1);
                yield grid(a);
            }
            case "ct1159-slice" -> {
                int n=pick(2,6),a=pick(0,n-1),b=pick(0,n-1),c=pick(0,n-1),s=pick(1,3),e=pick(4,7);
                yield lines(n,a+":start:0 "+b+":start:"+s+" "+b+":end:"+e+" "+c+":start:8 "+c+":end:10 "+a+":end:12");
            }
            case "ct1152-hash" -> "a.b+"+word("ab",3)+"@x.com ab@x.com "+word("abc",3)+"@x.com";
            case "ct1154-queue" -> lines(line(values(length(),1,9)),line(values(4,0,9)));
            case "ct1155-post" -> sample("ct691-post");
            case "ct1160-recursive" -> sample("nary-codec-depth");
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

    private static void postorder(Node n, StringJoiner out) {
        if (n == null) return;
        postorder(n.left, out);
        postorder(n.right, out);
        out.add(String.valueOf(n.value));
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
