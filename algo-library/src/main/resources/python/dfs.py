class Solution:  # @4 把解法和辅助方法放在同一类中。
    def dfs(self, n: int, start: int, edges: list[list[int]]) -> list[int]:  # @5
        g = []  # @6
        for i in range(n):  # @7
            g.append([])  # @- 将新元素追加到 g 末尾。
        for e in edges:  # @8
            g[e[0]].append(e[1])  # @9
            g[e[1]].append(e[0])  # @10
        order = []  # @12
        self.visit(start, g, [False] * n, order)  # @13
        return order  # @14

    def visit(self, u: int, g: list[list[int]], seen: list[bool], order: list[int]) -> None:  # @17
        seen[u] = True  # @18
        order.append(u)  # @19
        for v in g[u]:  # @20
            if not seen[v]:  # @21
                self.visit(v, g, seen, order)  # @22
        return  # @25
# %%
def solve(data, s):
    n = data.range(data.num(), 1, 16)
    start = data.range(data.num(), 0, n - 1)
    e = data.grid()
    data.check(len(e) <= 48, '最多 48 条边')
    for r in e:
        data.check(len(r) == 2, '每条边需要 2 个数')
        data.range(r[0], 0, n - 1)
        data.range(r[1], 0, n - 1)
    return s.dfs(n, start, e)
