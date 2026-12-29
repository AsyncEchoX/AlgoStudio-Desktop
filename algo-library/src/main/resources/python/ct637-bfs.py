from collections import deque  # @- 导入双端队列。


class Solution:  # @4 封装本题解法。
    def treeDiameter(self, n, edges):  # @5
        adj = []  # @6
        for i in range(n):  # @7
            adj.append([])  # @8
        for e in edges:  # @10
            adj[e[0]].append(e[1])  # @11
            adj[e[1]].append(e[0])  # @12
        parent = [0] * n  # @14
        start = last = 0  # @15
        for turn in range(2):  # @16
            parent = [-2] * n  # @17
            parent[start] = -1  # @18
            q = deque()  # @19
            q.append(start)  # @20
            while q:  # @21
                last = q.popleft()  # @22
                for v in adj[last]:  # @23
                    if parent[v] == -2:  # @24
                        parent[v] = last  # @25
                        q.append(v)  # @26
            start = last  # @30
        path = []  # @32
        while last != -1:  # @33
            path.append(last)  # @34
            last = parent[last]  # @35
        length = len(path) - 1  # @37
        return length  # @38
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
