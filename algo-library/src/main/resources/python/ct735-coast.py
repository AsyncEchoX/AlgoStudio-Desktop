from collections import deque  # @- 引入支持首尾常数时间操作的队列。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def numEnclaves(self, grid: list[list[int]]) -> int:  # @5
        m = len(grid)  # @6
        n = len(grid[0])  # @7
        delta = [-1, 0, 1, 0, -1]  # @8
        total = 0  # @9
        q = deque()  # @10
        for i in range(0, m):  # @11
            for j in range(0, n):  # @12
                if grid[i][j] == 1:  # @13
                    total += 1  # @14
                    if i == 0 or j == 0 or i == m - 1 or j == n - 1:  # @15
                        grid[i][j] = 0  # @16
                        q.append(i * n + j)  # @17
        while q:  # @22
            id = q.popleft()  # @23
            total -= 1  # @24
            r = id // n  # @25
            c = id % n  # @26
            for d in range(0, 4):  # @27
                u = r + delta[d]  # @28
                v = c + delta[d + 1]  # @29
                if u >= 0 and u < m and v >= 0 and v < n:  # @30
                    if grid[u][v] == 1:  # @31
                        grid[u][v] = 0  # @32
                        q.append(u * n + v)  # @33
        return total  # @38
# %%
def solve(data, s):
    a = data.grid()
    data.check(1 <= len(a) <= 6 and len(a[0]) <= 6, "网格尺寸无效。")
    for row in a:
        for x in row:
            data.range(x, 0, 1)
    return s.numEnclaves(a)
