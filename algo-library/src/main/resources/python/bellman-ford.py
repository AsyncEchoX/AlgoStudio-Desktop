class Solution:  # @4 把解法和辅助方法放在同一类中。
    def shortest(self, n: int, start: int, edges: list[list[int]]) -> list[int]:  # @5 可达负环用 None 表示
        INF = (2**63 - 1)  # @6
        dist = [0] * n  # @7 距离可超过单条边权，后面先把不可达的位置设为哨兵值。
        dist[:] = [INF] * len(dist)  # @8
        dist[start] = 0  # @9
        for round in range(1, n):  # @10
            changed = False  # @11
            for e in edges:  # @12
                u, v, w = e[0], e[1], e[2]  # @13
                if dist[u] == INF:  # @14
                    continue  # @15
                nd = dist[u] + w  # @17
                if nd < dist[v]:  # @18
                    dist[v] = nd  # @19
                    changed = True  # @20
            if not changed:  # @23
                break  # @24
        for e in edges:  # @27
            u, v = e[0], e[1]  # @28
            if dist[u] != INF and dist[u] + e[2] < dist[v]:  # @29
                return None  # @30 调用者把 None 转为可达负环提示
        return dist  # @33
# %%
def solve(data, s):
    n = data.range(data.num(), 1, 16)
    start = data.range(data.num(), 0, n - 1)
    e = data.grid()
    data.check(len(e) <= 48, '最多 48 条边')
    for r in e:
        data.check(len(r) == 3, '每条边需要 3 个数')
        data.range(r[0], 0, n - 1)
        data.range(r[1], 0, n - 1)
    d = s.shortest(n, start, e)
    if d is None:
        return '可达负环'
    display = [None] * n
    for i in range(n):
        display[i] = '∞' if d[i] == (2**63 - 1) else str(d[i])
    return display
