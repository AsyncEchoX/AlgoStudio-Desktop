from collections import deque  # @- 双端队列 deque 的两端都支持常数时间的插入与删除。


class Solution:  # @4 把解法和辅助方法放在同一类中。
    def bfs(self, n: int, start: int, edges: list[list[int]]) -> list[int]:  # @5
        g = []  # @6
        for i in range(n):  # @7
            g.append([])  # @- 将新元素追加到 g 末尾。
        for e in edges:  # @8
            g[e[0]].append(e[1])  # @9
            g[e[1]].append(e[0])  # @10
        dist = [0] * n  # @12
        dist[:] = [-1] * len(dist)  # @13
        q = deque()  # @14
        order = []  # @15
        dist[start] = 0  # @16
        q.append(start)  # @17
        while q:  # @18
            u = q.popleft()  # @19
            order.append(u)  # @20
            for v in g[u]:  # @21
                if dist[v] == -1:  # @22
                    dist[v] = dist[u] + 1  # @23
                    q.append(v)  # @24
        return order  # @28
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
    return s.bfs(n, start, e)
