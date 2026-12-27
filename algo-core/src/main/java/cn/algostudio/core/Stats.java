package cn.algostudio.core;

public record Stats(int comparisons, int swaps, int accesses, int calls, int maxDepth, int states, int events) {
    public static final Stats ZERO = new Stats(0,0,0,0,0,0,0);
}
