class Solution:  # @4 把解法和辅助方法放在同一类中。
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:  # @5
        g = []  # @6
        for i in range(numCourses):  # @7
            g.append([])  # @- 将新元素追加到 g 末尾。
        for p in prerequisites:  # @8
            g[p[1]].append(p[0])  # @- 将新元素追加到 g[p[1]] 末尾。
        color = [0] * numCourses  # @9
        for i in range(numCourses):  # @10
            if color[i] == 0 and self.hasCycle(i, g, color):  # @11
                return False  # @12
        return True  # @15

    def hasCycle(self, u: int, g: list[list[int]], color: list[int]) -> bool:  # @18
        color[u] = 1  # @19
        for v in g[u]:  # @20
            if color[v] == 1:  # @21
                return True  # @22
            if color[v] == 0 and self.hasCycle(v, g, color):  # @24
                return True  # @25
        color[u] = 2  # @28
        return False  # @29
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
