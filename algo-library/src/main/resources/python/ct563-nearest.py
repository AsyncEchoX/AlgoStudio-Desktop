class Solution:  # @4 封装解法，每次处理一组独立输入。
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:  # @5
        inf = 100 * n + 1  # @6
        dist = [0] * (n + 1)  # @7
        dist[:] = [inf] * (n + 1)  # @8
        dist[k] = 0  # @9
        weight = [[0] * (n + 1) for _ in range(n + 1)]  # @10
        for i in range(0, n + 1):  # @11
            weight[i] = [inf] * (n + 1)  # @12
        for e in times:  # @14
            weight[e[0]][e[1]] = e[2]  # @15
        done = [0] * (n + 1)  # @17
        for r in range(0, n):  # @18
            u = 0  # @19
            for i in range(1, n + 1):  # @20
                if done[i] == 0 and dist[i] < dist[u]:  # @21
                    u = i  # @22
            if u == 0:  # @25
                return -1  # @26
            done[u] = 1  # @28
            for v in range(1, n + 1):  # @29
                dist[v] = min(dist[v], dist[u] + weight[u][v])  # @30
        latest = 0  # @33
        for i in range(1, n + 1):  # @34
            latest = max(latest, dist[i])  # @35
        return -1 if latest == inf else latest  # @37
# %%
def solve(data, s):
    h = data.ints()
    data.check(len(h) == 2, "首行需要节点数和源编号。")
    n = data.range(h[0], 1, 12)
    k = data.range(h[1], 1, n)
    a = data.grid()
    data.check(len(a) <= 36, "至多 36 条有向边。")
    seen = set()
    for e in a:
        data.check(len(e) == 3 and e[0] != e[1], "每条边需要两个不同端点和时间。")
        data.range(e[0], 1, n)
        data.range(e[1], 1, n)
        data.range(e[2], 0, 100)
        data.check(tuple(e[:2]) not in seen, "有向边不能重复。")
        seen.add(tuple(e[:2]))
    return s.networkDelayTime(a, n, k)
