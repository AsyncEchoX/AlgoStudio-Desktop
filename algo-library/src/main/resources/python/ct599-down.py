from collections import deque  # @- 引入支持首尾常数时间操作的队列。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def pacificAtlantic(self, heights: list[list[int]]) -> list[list[int]]:  # @5
        m = len(heights)  # @6
        n = len(heights[0])  # @7
        delta = [-1, 0, 1, 0, -1]  # @8
        out = []  # @9
        for i in range(0, m):  # @10
            for j in range(0, n):  # @11
                seen = [[0] * (n) for _ in range(m)]  # @12
                ocean = 0  # @13
                q = deque()  # @14
                seen[i][j] = 1  # @15
                q.append(i * n + j)  # @16
                while q:  # @17
                    id = q.popleft()  # @18
                    r = id // n  # @19
                    c = id % n  # @20
                    if r == 0 or c == 0:  # @21
                        ocean |= 1  # @22
                    if r == m-1 or c == n-1:  # @24
                        ocean |= 2  # @25
                    for d in range(0, 4):  # @27
                        u = r + delta[d]  # @28
                        v = c + delta[d + 1]  # @29
                        if u >= 0 and u < m and v >= 0 and v < n:  # @30
                            if seen[u][v] == 0 and heights[u][v] <= heights[r][c]:  # @31
                                seen[u][v] = 1  # @32
                                q.append(u * n + v)  # @33
                if ocean == 3:  # @38
                    out.append([i, j])  # @39
        return out  # @43
# %%
def solve(data, s):
    a = data.grid()
    data.check(1 <= len(a) <= 4 and len(a[0]) <= 4, "网格尺寸无效。")
    for row in a:
        for x in row:
            data.range(x, 0, 100)
    return s.pacificAtlantic(a)
