class Solution:  # @4 把解法和辅助方法放在同一类中。
    def mst(self, n: int, edges: list[list[int]]) -> int:  # @5 连通时返回最小费用，否则返回 None
        g = []  # @6
        for i in range(n):  # @7
            g.append([])  # @- 将新元素追加到 g 末尾。
        for e in edges:  # @8
            g[e[0]].append([e[1], e[2]])  # @9
            g[e[1]].append([e[0], e[2]])  # @10
        best = [0] * n  # @12
        best[:] = [(2**63 - 1)] * len(best)  # @13
        parent = [0] * n  # @14
        parent[:] = [-1] * len(parent)  # @15
        used = [False] * n  # @16
        cost = 0  # @17 从零开始累计每条入选边的权值。
        best[0] = 0  # @18
        for k in range(n):  # @19
            u = -1  # @20
            for i in range(n):  # @21
                if not used[i] and (u == -1 or best[i] < best[u]):  # @22
                    u = i  # @23
            if best[u] == (2**63 - 1):  # @26
                return None  # @27
            used[u] = True  # @29
            cost += best[u]  # @30
            for e in g[u]:  # @31
                v, w = e[0], e[1]  # @32
                if used[v]:  # @33
                    continue  # @- 跳过本轮剩余代码，进入下一轮。
                if w < best[v]:  # @34
                    best[v] = w  # @35
                    parent[v] = u  # @36
        return cost  # @40
# %%
def solve(data, s):
    n = data.range(data.num(), 1, 16)
    e = data.grid()
    data.check(len(e) <= 48, '最多 48 条边')
    for r in e:
        data.check(len(r) == 3, '每条边需要 3 个数')
        data.range(r[0], 0, n - 1)
        data.range(r[1], 0, n - 1)
    cost = s.mst(n, e)
    return '图不连通' if cost is None else cost
