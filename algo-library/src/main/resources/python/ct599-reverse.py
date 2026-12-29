from collections import deque  # @- 引入支持首尾常数时间操作的队列。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def pacificAtlantic(self, heights: list[list[int]]) -> list[list[int]]:  # @5
        m = len(heights)  # @6
        n = len(heights[0])  # @7
        delta = [-1, 0, 1, 0, -1]  # @8
        out = []  # @9
        reach = [[0] * (n) for _ in range(m)]  # @10
        for k in range(0, 2):  # @11
            bit = 1 << k  # @12
            q = deque()  # @13
            for i in range(0, m):  # @14
                for j in range(0, n):  # @15
                    if (k == 0 and (i == 0 or j == 0)) or (k == 1 and (i == m-1 or j == n-1)):  # @16
                        reach[i][j] |= bit  # @17
                        q.append(i * n + j)  # @18
            while q:  # @22
                id = q.popleft()  # @23
                r = id // n  # @24
                c = id % n  # @25
                for d in range(0, 4):  # @26
                    u = r + delta[d]  # @27
                    v = c + delta[d + 1]  # @28
                    if u >= 0 and u < m and v >= 0 and v < n:  # @29
                        if (reach[u][v] & bit) == 0 and heights[u][v] >= heights[r][c]:  # @30
                            reach[u][v] |= bit  # @31
                            q.append(u * n + v)  # @32
        for i in range(0, m):  # @38
            for j in range(0, n):  # @39
                if reach[i][j] == 3:  # @40
                    out.append([i, j])  # @41
        return out  # @45
# %%
def solve(data, s):
    a = data.grid()
    data.check(1 <= len(a) <= 4 and len(a[0]) <= 4, "网格尺寸无效。")
    for row in a:
        for x in row:
            data.range(x, 0, 100)
    return s.pacificAtlantic(a)
