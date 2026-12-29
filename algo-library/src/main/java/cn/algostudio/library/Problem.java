package cn.algostudio.library;

import cn.algostudio.core.Lesson;
import java.util.Set;

/** Link to the problem statement. A related exercise never assigns a course to the Hot 100. */
public record Problem(int number,String slug,boolean related) {
    private static final Set<String> RELATED=Set.of(
        "ct1094-swap","ct1094-cycle",
        "ct664-swap","ct664-front",
        "ct656-borrow","ct656-complement",
        "ct561-sides","ct561-area",
        "bellman-ford","bfs","bst","compression","dfs","difference","factorial",
        "floyd","heap-ops","knapsack-01","knapsack-full","kruskal","linear","prim",
        "upper","fenwick","segment-tree","prefix","prefix-grid","trie","min-stack",
        "dijkstra","lru","stream-median","compress","bubble","selection","insertion","lower","window-slow",
        "odd-even-sorted", "odd-even-divide", "dependency-kahn", "dependency-colors",
        "cycle-return-ways", "cycle-return-combos", "base36-carry", "base36-columns",
        "chinese-number-groups", "chinese-number-stream", "ip-byte-shifts", "ip-radix-256",
        "subtract-borrow", "subtract-complement", "small-sum-merge", "small-sum-fenwick",
        "small-sum-pairs", "parse-chinese-sections", "parse-chinese-divide", "kth-sorted-partition",
        "kth-sorted-halves", "kth-sorted-cursors", "cube-root-newton", "cube-root-bisect",
        "two-stacks-insertion", "two-stacks-selection", "wood-cut-binary", "wood-cut-quotients",
        "min-product-stack", "min-product-expand", "tree-successor-up", "tree-successor-inorder",
        "url-reverse-scan", "url-reverse-split");
    public Problem{
        if(number<1||!slug.matches("[A-Za-z0-9]+(-[A-Za-z0-9]+)*"))
            throw new IllegalArgumentException("力扣链接格式无效 "+slug);
    }
    public static Problem of(Lesson l){
        return switch(l.id()){
            case "avl" -> new Problem(1382,"balance-a-binary-search-tree",true);
            case "red-black" -> new Problem(220,"contains-duplicate-iii",true);
            case "list-editor","double-editor","ring-editor" -> new Problem(707,"design-linked-list",true);
            case "hash-editor" -> new Problem(706,"design-hashmap",true);
            case "array-editor" -> new Problem(27,"remove-element",true);
            case "queue-editor" -> new Problem(622,"design-circular-queue",true);
            case "deque-editor" -> new Problem(641,"design-circular-deque",true);
            case "stack-editor" -> new Problem(225,"implement-stack-using-queues",true);
            default -> new Problem(l.leetcode(),l.slug(),RELATED.contains(l.id()));
        };
    }
    public String url(){return "https://leetcode.cn/problems/"+slug+"/";}
    public String code(){
        return switch(slug) {
            case "lian-biao-zhong-dao-shu-di-kge-jie-dian-lcof" -> "LCR 140";
            case "shu-de-zi-jie-gou-lcof" -> "LCR 143";
            case "shu-zu-zhong-de-ni-xu-dui-lcof" -> "LCR 170";
            case "yong-liang-ge-zhan-shi-xian-dui-lie-lcof" -> "LCR 125";
            case "er-cha-sou-suo-shu-yu-shuang-xiang-lian-biao-lcof" -> "LCR 155";
            case "zui-xiao-de-kge-shu-lcof" -> "LCR 159";
            case "er-cha-sou-suo-shu-de-di-kda-jie-dian-lcof" -> "LCR 174";
            case "lian-xu-zi-shu-zu-de-zui-da-he-lcof" -> "LCR 161";
            case "fei-bo-na-qi-shu-lie-lcof" -> "LCR 126";
            case "qing-wa-tiao-tai-jie-wen-ti-lcof" -> "LCR 127";
            case "er-wei-shu-zu-zhong-de-cha-zhao-lcof" -> "LCR 121";
            case "yuan-quan-zhong-zui-hou-sheng-xia-de-shu-zi-lcof" -> "LCR 187";
            case "diao-zheng-shu-zu-shun-xu-shi-qi-shu-wei-yu-ou-shu-qian-mian-lcof" -> "LCR 139";
            case "shun-shi-zhen-da-yin-ju-zhen-lcof" -> "LCR 146";
            case "er-cha-shu-de-jing-xiang-lcof" -> "LCR 144";
            case "sum-lists-lcci" -> "面试题 02.05";
            case "shu-zu-zhong-chu-xian-ci-shu-chao-guo-yi-ban-de-shu-zi-lcof" -> "LCR 158";
            case "smallest-k-lcci" -> "面试题 17.14";
            case "bu-ke-pai-zhong-de-shun-zi-lcof" -> "LCR 186";
            case "liang-ge-lian-biao-de-di-yi-ge-gong-gong-jie-dian-lcof" -> "LCR 171";
            case "shu-zu-zhong-zhong-fu-de-shu-zi-lcof" -> "LCR 120";
            case "max-submatrix-lcci" -> "面试题 17.24";
            case "ba-shu-zu-pai-cheng-zui-xiao-de-shu-lcof" -> "LCR 164";
            case "er-cha-shu-zhong-he-wei-mou-yi-zhi-de-lu-jing-lcof" -> "LCR 153";
            case "zai-pai-xu-shu-zu-zhong-cha-zhao-shu-zi-lcof" -> "LCR 172";
            case "zui-chang-bu-han-zhong-fu-zi-fu-de-zi-zi-fu-chuan-lcof" -> "LCR 167";
            case "xuan-zhuan-shu-zu-de-zui-xiao-shu-zi-lcof" -> "LCR 128";
            case "er-cha-sou-suo-shu-de-hou-xu-bian-li-xu-lie-lcof" -> "LCR 152";
            case "cong-shang-dao-xia-da-yin-er-cha-shu-iii-lcof" -> "LCR 151";
            case "compress-string-lcci" -> "面试题 01.06";
            case "fan-zhuan-lian-biao-lcof" -> "LCR 141";
            case "hanota-lcci" -> "面试题 08.06";
            case "search-rotate-array-lcci" -> "面试题 10.03";
            case "fu-za-lian-biao-de-fu-zhi-lcof" -> "LCR 154";
            case "zhan-de-ya-ru-dan-chu-xu-lie-lcof" -> "LCR 148";
            case "zhong-jian-er-cha-shu-lcof" -> "LCR 124";
            case "di-yi-ge-zhi-chu-xian-yi-ci-de-zi-fu-lcof" -> "LCR 169";
            case "lru-cache-lcci" -> "面试题 16.25";
            case "zi-fu-chuan-de-pai-lie-lcof" -> "LCR 157";
            case "ba-shu-zi-fan-yi-cheng-zi-fu-chuan-lcof" -> "LCR 165";
            case "eight-queens-lcci" -> "面试题 08.12";
            case "rotate-matrix-lcci" -> "面试题 01.07";
            case "he-wei-sde-lian-xu-zheng-shu-xu-lie-lcof" -> "LCR 180";
            case "nge-tou-zi-de-dian-shu-lcof" -> "LCR 185";
            case "1nzheng-shu-zhong-1chu-xian-de-ci-shu-lcof" -> "LCR 162";
            case "ju-zhen-zhong-de-lu-jing-lcof" -> "LCR 129";
            case "jian-sheng-zi-lcof" -> "LCR 131";
            case "bu-yong-jia-jian-cheng-chu-zuo-jia-fa-lcof" -> "LCR 190";
            case "hua-dong-chuang-kou-de-zui-da-zhi-lcof" -> "LCR 183";
            case "smallest-difference-lcci" -> "面试题 16.06";
            case "da-yin-cong-1dao-zui-da-de-nwei-shu-lcof" -> "LCR 135";
            case "kth-node-from-end-of-list-lcci" -> "面试题 02.02";
            case "he-bing-liang-ge-pai-xu-de-lian-biao-lcof" -> "LCR 142";
            case "shu-ju-liu-zhong-de-zhong-wei-shu-lcof" -> "LCR 160";
            case "gu-piao-de-zui-da-li-run-lcof" -> "LCR 188";
            case "robot-in-a-grid-lcci" -> "面试题 08.02";
            case "one-away-lcci" -> "面试题 01.05";
            case "recursive-mulitply-lcci" -> "面试题 08.05";
            case "er-jin-zhi-zhong-1de-ge-shu-lcof" -> "LCR 133";
            case "dui-lie-de-zui-da-zhi-lcof" -> "LCR 184";
            case "zheng-ze-biao-da-shi-pi-pei-lcof" -> "LCR 137";
            case "que-shi-de-shu-zi-lcof" -> "LCR 173";
            case "fan-zhuan-dan-ci-shun-xu-lcof" -> "LCR 181";
            case "sort-of-stacks-lcci" -> "面试题 03.05";
            case "successor-lcci" -> "面试题 04.06";
            case "ba-zi-fu-chuan-zhuan-huan-cheng-zheng-shu-lcof" -> "LCR 192";
            case "zui-xiao-tiao-yue-ci-shu" -> "LCP 09";
            case "intersection-of-two-linked-lists-lcci" -> "面试题 02.07";
            case "calculator-lcci" -> "面试题 16.26";
            case "longest-word-lcci" -> "面试题 17.15";
            case "ji-qi-ren-de-yun-dong-fan-wei-lcof" -> "LCR 130";
            case "coin-lcci" -> "面试题 08.11";
            case "sub-sort-lcci" -> "面试题 16.16";
            case "shan-chu-lian-biao-de-jie-dian-lcof" -> "LCR 136";
            case "missing-two-lcci" -> "面试题 17.19";
            case "pile-box-lcci" -> "面试题 08.13";
            case "shu-zi-xu-lie-zhong-mou-yi-wei-de-shu-zi-lcof" -> "LCR 163";
            case "chou-shu-lcof" -> "LCR 168";
            case "cong-shang-dao-xia-da-yin-er-cha-shu-ii-lcof" -> "LCR 150";
            case "li-wu-de-zui-da-jie-zhi-lcof" -> "LCR 166";
            case "shu-zhi-de-zheng-shu-ci-fang-lcof" -> "LCR 134";
            case "shu-zu-zhong-shu-zi-chu-xian-de-ci-shu-ii-lcof" -> "LCR 178";
            case "gou-jian-cheng-ji-shu-zu-lcof" -> "LCR 191";
            case "ti-huan-kong-ge-lcof" -> "LCR 122";
            case "remove-duplicate-node-lcci" -> "面试题 02.01";
            case "er-cha-shu-de-shen-du-lcof" -> "LCR 175";
            case "xun-bao" -> "LCP 13";
            case "sorted-merge-lcci" -> "面试题 10.01";
            case "2vYnGI" -> "LCP 18";
            case "swap-numbers-lcci" -> "面试题 16.01";
            case "partition-list-lcci" -> "面试题 02.04";
            case "circus-tower-lcci" -> "面试题 17.08";
            case "linked-list-cycle-lcci" -> "面试题 02.08";
            case "shortest-supersequence-lcci" -> "面试题 17.18";
            case "is-unique-lcci" -> "面试题 01.01";
            case "er-cha-shu-de-zui-jin-gong-gong-zu-xian-lcof" -> "LCR 194";
            case "jian-sheng-zi-ii-lcof" -> "LCR 132";
            case "three-steps-problem-lcci" -> "面试题 08.01";
            case "baby-names-lcci" -> "面试题 17.07";
            case "biao-shi-shu-zhi-de-zi-fu-chuan-lcof" -> "LCR 138";
            case "find-longest-subarray-lcci" -> "面试题 17.05";
            case "er-cha-sou-suo-shu-de-zui-jin-gong-gong-zu-xian-lcof" -> "LCR 193";
            case "cong-shang-dao-xia-da-yin-er-cha-shu-lcof" -> "LCR 149";
            case "ping-heng-er-cha-shu-lcof" -> "LCR 176";
            case "cong-wei-dao-tou-da-yin-lian-biao-lcof" -> "LCR 123";
            case "he-wei-sde-liang-ge-shu-zi-lcof" -> "LCR 179";
            case "word-transformer-lcci" -> "面试题 17.22";
            case "qiu-12n-lcof" -> "LCR 189";
            case "dui-cheng-de-er-cha-shu-lcof" -> "LCR 145";
            case "shu-zu-zhong-shu-zi-chu-xian-de-ci-shu-lcof" -> "LCR 177";
            case "intersection-lcci" -> "面试题 16.03";
            case "zuo-xuan-zhuan-zi-fu-chuan-lcof" -> "LCR 182";
            case "maximum-lcci" -> "面试题 16.07";
            case "implement-queue-using-stacks-lcci" -> "面试题 03.04";
            case "sparse-array-search-lcci" -> "面试题 10.05";
            case "langtons-ant-lcci" -> "面试题 16.22";
            case "magic-index-lcci" -> "面试题 08.03";
            case "xiao-zhang-shua-ti-ji-hua" -> "LCP 12";
            case "words-frequency-lcci" -> "面试题 16.02";
            case "pattern-matching-lcci" -> "面试题 16.18";
            case "string-rotation-lcci" -> "面试题 01.09";
            case "legal-binary-search-tree-lcci" -> "面试题 04.05";
            case "chuan-di-xin-xi" -> "LCP 07";
            case "route-between-nodes-lcci" -> "面试题 04.01";
            case "min-stack-lcci" -> "面试题 03.02";
            case "string-to-url-lcci" -> "面试题 01.03";
            case "minimum-height-tree-lcci" -> "面试题 04.02";
            case "binode-lcci" -> "面试题 17.12";
            case "t9-lcci" -> "面试题 16.20";
            case "bao-han-minhan-shu-de-zhan-lcof" -> "LCR 147";
            case "living-people-lcci" -> "面试题 16.10";
            case "delete-middle-node-lcci" -> "面试题 02.03";
            case "broken-board-dominoes" -> "LCP 04";
            case "nGK0Fy" -> "LCP 17";
            case "stack-of-plates-lcci" -> "面试题 03.03";
            case "volume-of-histogram-lcci" -> "面试题 17.21";
            default -> Integer.toString(number);
        };
    }
    /** Keep old Offer/LCCI names searchable while linking to the current problem page. */
    static boolean matches(String key,Problem p) {
        return switch(key) {
            // CodeTop 908 labels the sales query as 1485. LeetCode 1485 is an unrelated tree problem.
            case "1485" -> p.code().equals("1484") && p.slug().equals("group-sold-products-by-the-date");
            case "剑指 Offer 19" -> p.code().equals("LCR 137");
            case "剑指 Offer 53 - II" -> p.code().equals("LCR 173");
            case "剑指 Offer 22" -> p.code().equals("LCR 140");
            case "剑指 Offer 26" -> p.code().equals("LCR 143");
            case "剑指 Offer 51" -> p.code().equals("LCR 170");
            case "剑指 Offer 09" -> p.code().equals("LCR 125");
            case "剑指 Offer 36" -> p.code().equals("LCR 155");
            case "剑指 Offer 40" -> p.code().equals("LCR 159");
            case "剑指 Offer 54" -> p.code().equals("LCR 174");
            case "剑指 Offer 42" -> p.code().equals("LCR 161");
            case "剑指 Offer 10- I" -> p.code().equals("LCR 126");
            case "剑指 Offer 10- II" -> p.code().equals("LCR 127");
            case "剑指 Offer 04" -> p.code().equals("LCR 121");
            case "剑指 Offer 62" -> p.code().equals("LCR 187");
            case "剑指 Offer 21" -> p.code().equals("LCR 139");
            case "剑指 Offer 29" -> p.code().equals("LCR 146");
            case "剑指 Offer 27" -> p.code().equals("LCR 144");
            case "面试题 02.05" -> p.code().equals("面试题 02.05");
            case "剑指 Offer 39" -> p.code().equals("LCR 158");
            case "面试题 17.14" -> p.code().equals("面试题 17.14");
            case "剑指 Offer 61" -> p.code().equals("LCR 186");
            case "剑指 Offer 52" -> p.code().equals("LCR 171");
            case "剑指 Offer 03" -> p.code().equals("LCR 120");
            case "面试题 17.24" -> p.code().equals("面试题 17.24");
            case "剑指 Offer 45" -> p.code().equals("LCR 164");
            case "剑指 Offer 34" -> p.code().equals("LCR 153");
            case "剑指 Offer 53 - I" -> p.code().equals("LCR 172");
            case "剑指 Offer 48" -> p.code().equals("LCR 167");
            case "剑指 Offer 11" -> p.code().equals("LCR 128");
            case "剑指 Offer 33" -> p.code().equals("LCR 152");
            case "剑指 Offer 32 - III" -> p.code().equals("LCR 151");
            case "面试题 01.06" -> p.code().equals("面试题 01.06");
            case "剑指 Offer 24" -> p.code().equals("LCR 141");
            case "面试题 08.06" -> p.code().equals("面试题 08.06");
            case "面试题 10.03" -> p.code().equals("面试题 10.03");
            case "剑指 Offer 35" -> p.code().equals("LCR 154");
            case "剑指 Offer 31" -> p.code().equals("LCR 148");
            case "剑指 Offer 07" -> p.code().equals("LCR 124");
            case "剑指 Offer 50" -> p.code().equals("LCR 169");
            case "面试题 16.25" -> p.code().equals("面试题 16.25");
            case "剑指 Offer 38" -> p.code().equals("LCR 157");
            case "剑指 Offer 46" -> p.code().equals("LCR 165");
            case "面试题 08.12" -> p.code().equals("面试题 08.12");
            case "面试题 01.07" -> p.code().equals("面试题 01.07");
            case "剑指 Offer 57 - II" -> p.code().equals("LCR 180");
            case "剑指 Offer 60" -> p.code().equals("LCR 185");
            case "剑指 Offer 43" -> p.code().equals("LCR 162");
            case "剑指 Offer 12" -> p.code().equals("LCR 129");
            case "剑指 Offer 14- I" -> p.code().equals("LCR 131");
            case "剑指 Offer 65" -> p.code().equals("LCR 190");
            case "剑指 Offer 59 - I" -> p.code().equals("LCR 183");
            case "面试题 16.06" -> p.code().equals("面试题 16.06");
            case "剑指 Offer 17" -> p.code().equals("LCR 135");
            case "面试题 02.02" -> p.code().equals("面试题 02.02");
            case "剑指 Offer 25" -> p.code().equals("LCR 142");
            case "剑指 Offer 41" -> p.code().equals("LCR 160");
            case "剑指 Offer 63" -> p.code().equals("LCR 188");
            case "面试题 08.02" -> p.code().equals("面试题 08.02");
            case "面试题 01.05" -> p.code().equals("面试题 01.05");
            case "面试题 08.05" -> p.code().equals("面试题 08.05");
            case "剑指 Offer 15" -> p.code().equals("LCR 133");
            case "剑指 Offer 59 - II" -> p.code().equals("LCR 184");
            case "剑指 Offer 58 - I" -> p.code().equals("LCR 181");
            case "补充题1" -> p.related() && p.slug().equals("sort-list");
            case "补充题23" -> p.related() && p.slug().equals("course-schedule");
            case "补充题2" -> p.related() && p.slug().equals("number-of-ways-to-stay-in-the-same-place-after-some-steps");
            case "补充题9" -> p.related() && p.slug().equals("add-strings");
            case "补充题14" -> p.related() && p.slug().equals("integer-to-english-words");
            case "补充题22" -> p.related() && p.slug().equals("validate-ip-address");
            case "补充题21" -> p.related() && p.slug().equals("add-strings");
            case "补充题8" -> p.related() && p.slug().equals("count-of-smaller-numbers-after-self");
            case "补充题13" -> p.related() && p.slug().equals("integer-to-english-words");
            case "补充题17" -> p.related() && p.slug().equals("median-of-two-sorted-arrays");
            case "补充题20" -> p.related() && p.slug().equals("sqrtx");
            case "补充题24" -> p.related() && p.slug().equals("sort-of-stacks-lcci");
            case "补充题7" -> p.related() && p.slug().equals("maximum-candies-allocated-to-k-children");
            case "补充题3" -> p.related() && p.slug().equals("maximum-subarray-min-product");
            case "补充题12" -> p.related() && p.slug().equals("successor-lcci");
            case "补充题11" -> p.related() && p.slug().equals("reverse-words-in-a-string");
            case "剑指 Offer 67" -> p.code().equals("LCR 192");
            case "剑指 Offer 13" -> p.code().equals("LCR 130");
            case "剑指 Offer 18" -> p.code().equals("LCR 136");
            case "补充题19" -> p.related() && p.slug().equals("largest-triangle-area");
            case "剑指 Offer 44" -> p.code().equals("LCR 163");
            case "剑指 Offer 49" -> p.code().equals("LCR 168");
            case "剑指 Offer 32 - II" -> p.code().equals("LCR 150");
            case "剑指 Offer 47" -> p.code().equals("LCR 166");
            case "剑指 Offer 16" -> p.code().equals("LCR 134");
            case "剑指 Offer 56 - II" -> p.code().equals("LCR 178");
            case "剑指 Offer 66" -> p.code().equals("LCR 191");
            case "补充题10" -> p.related() && p.slug().equals("add-strings");
            case "剑指 Offer 05" -> p.code().equals("LCR 122");
            case "剑指 Offer 55 - I" -> p.code().equals("LCR 175");
            case "补充题18" -> p.related() && p.slug().equals("reverse-linked-list");
            case "剑指 Offer 68 - II" -> p.code().equals("LCR 194");
            case "剑指 Offer 14- II" -> p.code().equals("LCR 132");
            case "剑指 Offer 20" -> p.code().equals("LCR 138");
            case "剑指 Offer 68 - I" -> p.code().equals("LCR 193");
            case "剑指 Offer 32 - I" -> p.code().equals("LCR 149");
            case "剑指 Offer 55 - II" -> p.code().equals("LCR 176");
            case "剑指 Offer 06" -> p.code().equals("LCR 123");
            case "剑指 Offer 57" -> p.code().equals("LCR 179");
            case "剑指 Offer 64" -> p.code().equals("LCR 189");
            case "剑指 Offer 28" -> p.code().equals("LCR 145");
            case "剑指 Offer 56 - I" -> p.code().equals("LCR 177");
            case "剑指 Offer 58 - II" -> p.code().equals("LCR 182");
            case "剑指 Offer 30" -> p.code().equals("LCR 147");
            case "补充题15" -> p.related() && p.slug().equals("sort-an-array");
            default -> key.equals(p.code());
        };
    }
    public String label(){return (related?"力扣练习 ":"力扣 ")+code();}
}
