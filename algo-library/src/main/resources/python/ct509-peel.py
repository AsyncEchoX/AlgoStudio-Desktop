from collections import deque  # @- 以双端队列进行常数时间的队首删除。


class Solution:  # @4 封装本题解法。
    def findMinHeightTrees(self, n, edges):  # @5
        adj = []  # @6
        for i in range(n):  # @7
            adj.append([])  # @8
        for e in edges:  # @10
            adj[e[0]].append(e[1])  # @11
            adj[e[1]].append(e[0])  # @12
        degree = [0] * n  # @14
        leaves = deque()  # @15
        for i in range(n):  # @16
            degree[i] = len(adj[i])  # @17
            if degree[i] <= 1:  # @18
                leaves.append(i)  # @19
        remaining = n  # @22
        while remaining > 2:  # @23
            width = len(leaves)  # @24
            remaining -= width  # @25
            for k in range(width):  # @26
                u = leaves.popleft()  # @27
                degree[u] = 0  # @28
                for v in adj[u]:  # @29
                    if degree[v] > 0:  # @30
                        degree[v] -= 1  # @31
                        if degree[v] == 1:  # @32
                            leaves.append(v)  # @33
        result = list(leaves)  # @39
        result.sort()  # @40
        return result  # @41
# %%
def solve(data, s):
    n = data.range(data.num(), 1, 24)
    edges = data.grid()
    data.check(len(edges) == n - 1, "树应有 n-1 条边。")
    group = list(range(n))
    for e in edges:
        data.check(len(e) == 2, "每条边要有两个端点。")
        a, b = [group[data.range(v, 0, n-1)] for v in e]
        data.check(a != b, "树中不能有环或重边。")
        group = [a if x == b else x for x in group]
    return s.findMinHeightTrees(n, edges)
