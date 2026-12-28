from collections import deque  # @- 双端队列 deque 的两端都支持常数时间的插入与删除。


class Solution:  # @4 把解法和辅助方法放在同一类中。
    def canFinish(self, n: int, edges: list[list[int]]) -> bool:  # @5
        g = []  # @6
        degree = [0] * n  # @7
        q = deque()  # @8
        count = 0  # @9
        for i in range(n):  # @10
            g.append([])  # @11
        for edge in edges:  # @13
            u, v = edge[1], edge[0]  # @14
            g[u].append(v)  # @15
            degree[v] += 1  # @16
        for i in range(n):  # @18
            if degree[i] == 0:  # @19
                q.append(i)  # @20
        while q:  # @23
            u = q.popleft()  # @24
            count += 1  # @25
            for v in g[u]:  # @26
                degree[v] -= 1  # @27
                if degree[v] == 0:  # @28
                    q.append(v)  # @29
        return count == n  # @33
# %%
def solve(data, s):
    n = data.range(data.num(), 1, 16)
    e = data.grid()
    data.check(len(e) <= 48, '最多 48 条边')
    for r in e:
        data.check(len(r) == 2, '每条边需要 2 个数')
        data.range(r[0], 0, n - 1)
        data.range(r[1], 0, n - 1)
    return s.canFinish(n, e)
