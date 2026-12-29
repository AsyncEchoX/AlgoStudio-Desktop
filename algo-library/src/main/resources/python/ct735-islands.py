from collections import deque  # @- 引入双端队列，本题从同一端压入和弹出，作为栈使用。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def numEnclaves(self, grid: list[list[int]]) -> int:  # @5
        m = len(grid)  # @6
        n = len(grid[0])  # @7
        delta = [-1, 0, 1, 0, -1]  # @8
        total = 0  # @9
        stack = deque()  # @10
        for i in range(0, m):  # @11
            for j in range(0, n):  # @12
                if grid[i][j] == 1:  # @13
                    size = 0  # @14
                    edge = False  # @15
                    grid[i][j] = 0  # @16
                    stack.append(i * n + j)  # @17
                    while stack:  # @18
                        id = stack.pop()  # @19
                        size += 1  # @20
                        r = id // n  # @21
                        c = id % n  # @22
                        if r == 0 or c == 0 or r == m - 1 or c == n - 1:  # @23
                            edge = True  # @24
                        for d in range(0, 4):  # @26
                            u = r + delta[d]  # @27
                            v = c + delta[d + 1]  # @28
                            if u >= 0 and u < m and v >= 0 and v < n:  # @29
                                if grid[u][v] == 1:  # @30
                                    grid[u][v] = 0  # @31
                                    stack.append(u * n + v)  # @32
                    if edge == False:  # @37
                        total += size  # @38
        return total  # @43
# %%
def solve(data, s):
    a = data.grid()
    data.check(1 <= len(a) <= 6 and len(a[0]) <= 6, "网格尺寸无效。")
    for row in a:
        for x in row:
            data.range(x, 0, 1)
    return s.numEnclaves(a)
