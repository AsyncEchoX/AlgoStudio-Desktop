from collections import deque  # @- 引入支持首尾常数时间操作的队列。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def maxDistance(self, grid: list[list[int]]) -> int:  # @5
        m = len(grid)  # @6
        n = len(grid[0])  # @7
        dist = [[0] * (n) for _ in range(m)]  # @8
        delta = [-1, 0, 1, 0, -1]  # @9
        q = deque()  # @10
        for r in range(0, m):  # @11
            for c in range(0, n):  # @12
                if grid[r][c] == 1:  # @13
                    dist[r][c] = 0  # @14
                    q.append(r * n + c)  # @15
                else:  # @17
                    dist[r][c] = m + n  # @18
        while q:  # @22
            id = q.popleft()  # @23
            r = id // n  # @24
            c = id % n  # @25
            for d in range(0, 4):  # @26
                u = r + delta[d]  # @27
                v = c + delta[d + 1]  # @28
                if u >= 0 and u < m and v >= 0 and v < n:  # @29
                    if dist[u][v] == m + n:  # @30
                        dist[u][v] = dist[r][c] + 1  # @31
                        q.append(u * n + v)  # @32
        best = -1  # @37
        for r in range(0, m):  # @38
            for c in range(0, n):  # @39
                if grid[r][c] == 0 and dist[r][c] < m + n:  # @40
                    best = max(best, dist[r][c])  # @41
        return best  # @45
# %%
def solve(data, s):
    a = data.grid()
    data.check(1 <= len(a) <= 6 and len(a[0]) <= 6 and len(a) == len(a[0]), "网格尺寸无效。")
    for row in a:
        for x in row:
            data.range(x, 0, 1)
    return s.maxDistance(a)
