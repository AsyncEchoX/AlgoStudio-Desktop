from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def longestIncreasingPath(self, grid: list[list[int]]) -> int:  # @5
        m = len(grid)  # @6
        n = len(grid[0])  # @7
        degree = [[0] * n for _ in range(m)]  # @8
        queue = deque()  # @9
        step = [-1, 0, 1, 0, -1]  # @10
        for i in range(m):  # @11
            for j in range(n):  # @12
                for k in range(4):  # @13
                    r = i + step[k]  # @14
                    c = j + step[k + 1]  # @15
                    if (0 <= r and r < m) and (0 <= c and c < n) and grid[r][c] > grid[i][j]:  # @16
                        degree[i][j] += 1  # @17
                if degree[i][j] == 0:  # @20
                    queue.append(i * n + j)  # @21
        levels = 0  # @25
        while len(queue) > 0:  # @26
            size = len(queue)  # @27
            levels += 1  # @28
            for p in range(size):  # @29
                i = queue[0] // n  # @30
                j = queue[0] % n  # @31
                queue.popleft()  # @32
                for k in range(4):  # @33
                    r = i + step[k]  # @34
                    c = j + step[k + 1]  # @35
                    if (0 <= r and r < m) and (0 <= c and c < n) and grid[r][c] < grid[i][j]:  # @36
                        degree[r][c] -= 1  # @37
                        if degree[r][c] == 0:  # @38
                            queue.append(r * n + c)  # @39
        return levels  # @45
# %%
def solve(data, s):
    grid = data.grid()
    data.check(1 <= len(grid) and len(grid) <= 7, "矩阵行数超出范围。")
    for rowCheck in grid:
        data.check(1 <= len(rowCheck) and len(rowCheck) <= 7, "矩阵列数超出范围。")
        for cell in rowCheck:
            data.check(-1000 <= cell and cell <= 1000, "请检查矩阵中的值。")
    return s.longestIncreasingPath(grid)
