from collections import deque  # @- 双端队列 deque 的两端都支持常数时间的插入与删除。


class Solution:  # @4 把解法和辅助方法放在同一类中。
    def findOrder(self, n: int, prerequisites: list[list[int]]) -> list[int]:  # @5
        g = []  # @6
        for i in range(n):  # @7
            g.append([])  # @- 将新元素追加到 g 末尾。
        degree = [0] * n  # @8
        for p in prerequisites:  # @9
            g[p[1]].append(p[0])  # @10
            degree[p[0]] += 1  # @11
        q = deque()  # @13
        order = [0] * n  # @14
        size = 0  # @15
        for i in range(n):  # @16
            if degree[i] == 0:  # @17
                q.append(i)  # @18
        while q:  # @21
            u = q.popleft()  # @22
            order[size] = u  # @23
            size += 1  # @- 更新 size，供下一步使用。
            for v in g[u]:  # @24
                degree[v] -= 1  # @25
                if degree[v] == 0:  # @26
                    q.append(v)  # @27
        return order if size == n else []  # @31
# %%
def solve(data, s):
    n = data.range(data.num(), 1, 16)
    e = data.grid()
    data.check(len(e) <= 48, '最多 48 条边')
    for r in e:
        data.check(len(r) == 2, '每条边需要 2 个数')
        data.range(r[0], 0, n - 1)
        data.range(r[1], 0, n - 1)
    return s.findOrder(n, e)
