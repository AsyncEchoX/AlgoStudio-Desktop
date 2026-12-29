class Solution:  # @4 封装解法，每次处理一组独立输入。
    def minimumEffortPath(self, heights: list[list[int]]) -> int:  # @5
        m = len(heights)  # @6
        n = len(heights[0])  # @7
        delta = [-1, 0, 1, 0, -1]  # @8
        size = m * n  # @9
        cost = [0] * (size + 1)  # @10
        cost[:] = [1000000000] * (size + 1)  # @11
        done = [0] * (size)  # @12
        cost[0] = 0  # @13
        for step in range(0, size):  # @14
            id = size  # @15
            for i in range(0, size):  # @16
                if done[i] == 0 and cost[i] < cost[id]:  # @17
                    id = i  # @18
            done[id] = 1  # @21
            r = id // n  # @22
            c = id % n  # @23
            for d in range(0, 4):  # @24
                u = r + delta[d]  # @25
                v = c + delta[d + 1]  # @26
                if u >= 0 and u < m and v >= 0 and v < n:  # @27
                    diff = abs(heights[r][c] - heights[u][v])  # @28
                    to = u * n + v  # @29
                    next = max(cost[id], diff)  # @30
                    cost[to] = min(cost[to], next)  # @31
        return cost[size-1]  # @35
# %%
def solve(data, s):
    a = data.grid()
    data.check(1 <= len(a) <= 5 and len(a[0]) <= 5, "网格尺寸无效。")
    for row in a:
        for x in row:
            data.range(x, 1, 100)
    return s.minimumEffortPath(a)
