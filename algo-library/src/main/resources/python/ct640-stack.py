class Solution:  # @4 封装解法，每次处理一组独立输入。
    def allPathsSourceTarget(self, graph: list[list[int]]) -> list[list[int]]:  # @5
        n = len(graph)  # @6
        out = []  # @7
        cursor = [0] * (n)  # @8
        path = [0]  # @9
        while path:  # @10
            d = len(path) - 1  # @11
            u = path[d]  # @12
            if u == n - 1:  # @13
                out.append(path.copy())  # @14
            if u == n - 1 or cursor[d] == len(graph[u]):  # @16
                path.pop()  # @17
            else:  # @19
                v = graph[u][cursor[d]]  # @20
                cursor[d] += 1  # @21
                path.append(v)  # @22
                cursor[d + 1] = 0  # @23
        return out  # @26
# %%
def solve(data, s):
    a=data.grid()
    n=len(a)
    data.check(2<=n<=6 and len(a[0])==n,"需要方阵。")
    g = [[j for j,x in enumerate(row) if data.range(x,0,1)] for row in a]
    d = [sum(row) for row in zip(*a)]
    for _ in range(n):
        data.check(0 in d, "图不能有环。")
        k = d.index(0)
        d[k] = -1
        for u in g[k]: d[u] -= 1
    return s.allPathsSourceTarget(g)
