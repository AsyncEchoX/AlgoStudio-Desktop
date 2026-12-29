from collections import deque  # @- 导入双端队列。


class Solution:  # @4 封装本题解法。
    def treeDiameter(self, n, edges):  # @5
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
        length = 0  # @22
        remaining = n  # @23
        while remaining > 2:  # @24
            width = len(leaves)  # @25
            length += 2  # @26
            remaining -= width  # @27
            for k in range(width):  # @28
                u = leaves.popleft()  # @29
                degree[u] = 0  # @30
                for v in adj[u]:  # @31
                    if degree[v] > 0:  # @32
                        degree[v] -= 1  # @33
                        if degree[v] == 1:  # @34
                            leaves.append(v)  # @35
        length += remaining - 1  # @41
        return length  # @42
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
    return s.treeDiameter(n, edges)
