from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def shortestPathBinaryMatrix(self, grid: list[list[int]]) -> int:  # @5
        n = len(grid)  # @6
        if grid[0][0] == 1 or grid[n - 1][n - 1] == 1:  # @7
            return -1  # @8
        dr = [-1, -1, -1, 0, 0, 1, 1, 1]  # @10
        dc = [-1, 0, 1, -1, 1, -1, 0, 1]  # @11
        dist = [[0] * n for _ in range(n)]  # @12
        dist[0][0] = 1  # @13
        queue = deque()  # @14
        queue.append(0)  # @15
        while len(queue) > 0:  # @16
            pos = queue[0]  # @17
            queue.popleft()  # @18
            r = pos // n  # @19
            c = pos % n  # @20
            if r == n - 1 and c == n - 1:  # @21
                return dist[r][c]  # @22
            for d in range(8):  # @24
                x = r + dr[d]  # @25
                y = c + dc[d]  # @26
                if (0 <= x and x < n) and (0 <= y and y < n) and grid[x][y] == 0 and dist[x][y] == 0:  # @27
                    dist[x][y] = dist[r][c] + 1  # @28
                    queue.append(x * n + y)  # @29
        return -1  # @33
# %%
def solve(data, s):
    grid = data.grid()
    data.check(1 <= len(grid) and len(grid) <= 8, "矩阵行数超出范围。")
    for rowCheck in grid:
        data.check(1 <= len(rowCheck) and len(rowCheck) <= 8, "矩阵列数超出范围。")
        for cell in rowCheck:
            data.check(0 <= cell and cell <= 1, "请检查矩阵中的值。")
    data.check(len(grid) == len(grid[0]), "请输入行列数相等的网格。")
    return s.shortestPathBinaryMatrix(grid)
