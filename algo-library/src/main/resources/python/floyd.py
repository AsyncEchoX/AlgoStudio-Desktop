class Solution:  # @4 把解法和辅助方法放在同一类中。
    def allPairs(self, n: int, edges: list[list[int]]) -> list[list[int]]:  # @5 返回全源最短距离，负环返回 None
        INF = (2**63 - 1)  # @6
        d = [[0] * n for _ in range(n)]  # @7
        for i in range(n):  # @8
            d[i][:] = [INF] * len(d[i])  # @9
            d[i][i] = 0  # @10
        for e in edges:  # @12
            d[e[0]][e[1]] = min(d[e[0]][e[1]], e[2])  # @13
        for k in range(n):  # @15
            for i in range(n):  # @16
                for j in range(n):  # @17
                    if d[i][k] == INF or d[k][j] == INF:  # @18
                        continue  # @- 跳过本轮剩余代码，进入下一轮。
                    via = d[i][k] + d[k][j]  # @19
                    d[i][j] = min(d[i][j], via)  # @20
        for i in range(n):  # @24
            if d[i][i] < 0:  # @25
                return None  # @26 调用者把 None 转为负环提示
        return d  # @29
# %%
def solve(data, s):
    n = data.range(data.num(), 1, 8)
    e = data.grid()
    data.check(len(e) <= 32, '最多 32 条边')
    for r in e:
        data.check(len(r) == 3, '每条边需要 3 个数')
        data.range(r[0], 0, n - 1)
        data.range(r[1], 0, n - 1)
    d = s.allPairs(n, e)
    if d is None:
        return '存在负环'
    display = [[None] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            display[i][j] = '∞' if d[i][j] == (2**63 - 1) else str(d[i][j])
    return display
