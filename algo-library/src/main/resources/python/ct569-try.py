from collections import deque  # @- 引入支持首尾常数时间操作的队列。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def largestIsland(self, grid: list[list[int]]) -> int:  # @5
        m = len(grid)  # @6
        n = len(grid[0])  # @7
        delta = [-1, 0, 1, 0, -1]  # @8
        best = 0  # @9
        for i in range(0, m):  # @10
            for j in range(0, n):  # @11
                if grid[i][j] == 0:  # @12
                    seen = [[0] * (n) for _ in range(m)]  # @13
                    seen[i][j] = 1  # @14
                    size = 0  # @15
                    q = deque()  # @16
                    q.append(i * n + j)  # @17
                    while q:  # @18
                        id = q.popleft()  # @19
                        size += 1  # @20
                        r = id // n  # @21
                        c = id % n  # @22
                        for d in range(0, 4):  # @23
                            u = r + delta[d]  # @24
                            v = c + delta[d + 1]  # @25
                            if u >= 0 and u < m and v >= 0 and v < n:  # @26
                                if grid[u][v] == 1 and seen[u][v] == 0:  # @27
                                    seen[u][v] = 1  # @28
                                    q.append(u * n + v)  # @29
                    best = max(best, size)  # @34
        return m * n if best == 0 else best  # @38
# %%
def solve(data, s):
    a = data.grid()
    data.check(1 <= len(a) <= 4 and len(a[0]) <= 4 and len(a) == len(a[0]), "网格尺寸无效。")
    for row in a:
        for x in row:
            data.range(x, 0, 1)
    return s.largestIsland(a)
