from collections import namedtuple  # @- 用命名元组保存一组字段，让队列或堆中的记录可以按字段读取。
from heapq import heappop, heappush  # @- heappush 维护小根堆，heappop 取出当前最小项并恢复堆序。


class Solution:  # @4 把解法和辅助方法放在同一类中。
    State = namedtuple('State', 'd id')  # @5

    def shortest(self, n: int, start: int, edges: list[list[int]]) -> list[int]:  # @7
        g = []  # @8
        for i in range(n):  # @9
            g.append([])  # @- 将新元素追加到 g 末尾。
        for e in edges:  # @10
            g[e[0]].append(e)  # @- 将新元素追加到 g[e[0]] 末尾。
        dist = [0] * n  # @11 每个顶点保存当前最短距离，尚未到达的位置随后会写入无穷大标记。
        dist[:] = [(2**63 - 1)] * len(dist)  # @12
        parent = [0] * n  # @13
        parent[:] = [-1] * len(parent)  # @14
        pq = []  # @15
        dist[start] = 0  # @17
        heappush(pq, Solution.State(0, start))  # @18
        while pq:  # @19
            p = heappop(pq)  # @20
            u = p.id  # @21
            if p.d != dist[u]:  # @22
                continue  # @23
            for e in g[u]:  # @25
                v = e[1]  # @26
                nd = p.d + e[2]  # @27
                if nd < dist[v]:  # @28
                    dist[v] = nd  # @29
                    parent[v] = u  # @30
                    heappush(pq, Solution.State(nd, v))  # @31
        for i in range(n):  # @35
            if dist[i] == (2**63 - 1):  # @36
                dist[i] = -1  # @37
        return dist  # @40
# %%
def solve(data, s):
    n = data.range(data.num(), 1, 16)
    start = data.range(data.num(), 0, n - 1)
    e = data.grid()
    data.check(len(e) <= 48, '边数最多 48 条')
    for r in e:
        data.check(len(r) == 3, '每条边都要写起点、终点与权值')
        data.range(r[0], 0, n - 1)
        data.range(r[1], 0, n - 1)
        data.check(r[2] >= 0, 'Dijkstra 要求非负边权，请改用 Bellman-Ford')
    return s.shortest(n, start, e)
