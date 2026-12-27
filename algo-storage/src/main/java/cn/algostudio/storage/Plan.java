package cn.algostudio.storage;

import java.util.*;

/** Six weeks, with the last week reserved for timed recall and retesting. */
public final class Plan {
    private Plan(){}
    public static final List<String> DEFAULT=List.of(
        "数组扫描与边界 · 二分查找、左右边界",
        "排序不变量 · 冒泡、插入与选择排序",
        "分治 · 快速排序、归并排序、堆排序",
        "前缀和与差分 · 区间和、二维前缀",
        "哈希检索 · 两数之和、异位词分组、连续序列",
        "双指针 · 移动零、三数之和、盛水容器",
        "第 1 周回顾 · 独立手写两种二分与快排",
        "滑动窗口 · 定长窗口、最长无重复子串",
        "变长窗口 · 最小覆盖、字母异位词",
        "链表指针 · 反转、合并、相交",
        "快慢指针 · 环形链表、倒数第 N 项",
        "链表分组与缓存 · K 组翻转、LRU",
        "栈与队列 · 括号、最小栈、解码",
        "第 2 周回顾 · 从空白文件写窗口与链表",
        "单调栈 · 每日温度、下一个更大元素",
        "贡献区间 · 柱状图矩形、接雨水",
        "单调队列与堆 · 窗口最大值、前 K 高频",
        "树的遍历 · 前中后序、层序与深度",
        "递归返回值 · 直径、路径和、最近公共祖先",
        "搜索树 · 验证、构造、查找第 K 小",
        "第 3 周回顾 · 画出树和单调结构的不变量",
        "回溯入门 · 子集、组合、全排列",
        "去重和剪枝 · 组合总和、括号生成、N 皇后",
        "贪心边界 · 两种跳跃游戏、划分字母区间",
        "动态规划五步法 · 爬楼梯、打家劫舍",
        "背包方向 · 0-1、完全背包、零钱兑换",
        "子序列 · 最长递增子序列、公共子序列",
        "第 4 周回顾 · 手推背包和编辑距离",
        "二维状态 · 不同路径、最小路径和、回文",
        "多状态 DP · 股票系列、最大乘积子数组",
        "图遍历 · 深度优先、广度优先、岛屿",
        "有向图 · 课程表、拓扑排序、最短路径",
        "带权图 · Dijkstra、Bellman-Ford、Floyd",
        "连通性 · 并查集、Prim、Kruskal",
        "进阶数据结构 · Trie、平衡树、树状数组与线段树",
        "集中复测 1 · 数组、二分与双指针错题",
        "集中复测 2 · 滑动窗口、链表与哈希错题",
        "集中复测 3 · 单调栈、单调队列与堆",
        "集中复测 4 · 二叉树和回溯，口述剪枝证明",
        "集中复测 5 · DP 五步法与背包变体",
        "集中复测 6 · 图论、贪心，限时模拟面试",
        "集中复测 7 · 随机抽题、讲解复杂度、复盘薄弱点"
    );
    public static int[] intervals(Store s){
        return parse(s.get("prefs","intervals","1,3,7,14,30"));
    }
    public static int[] parse(String text){
        int[] days=Arrays.stream(text.strip().split("[,，\\s]+")).mapToInt(Integer::parseInt).distinct().sorted().toArray();
        if(days.length<1||days.length>10||days[0]<1||days[days.length-1]>3650)
            throw new IllegalArgumentException("请填写 1 至 10 个天数，每项在 1 和 3650 之间。");
        return days;
    }
}
