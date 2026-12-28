package cn.algostudio.library;

import cn.algostudio.core.Lesson;
import java.util.Set;

/** Link to the problem statement. A related exercise never assigns a course to the Hot 100. */
public record Problem(int number,String slug,boolean related) {
    private static final Set<String> RELATED=Set.of(
        "bellman-ford","bfs","bst","compression","dfs","difference","factorial","fixed-window",
        "floyd","heap-ops","knapsack-01","knapsack-full","kruskal","linear","next-greater","prim",
        "union-find","upper","fenwick","segment-tree","prefix","prefix-grid","trie","min-stack",
        "dijkstra","lru","stream-median","compress","bubble","selection","insertion","lower","window-slow");
    public Problem{
        if(number<1||!slug.matches("[a-z0-9]+(-[a-z0-9]+)*"))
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
        return slug.equals("lian-biao-zhong-dao-shu-di-kge-jie-dian-lcof") ? "LCR 140" : Integer.toString(number);
    }
    public String label(){return (related?"力扣练习 ":"力扣 ")+code();}
}
