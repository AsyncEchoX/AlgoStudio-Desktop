class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def pathWithObstacles(self, grid: list[list[int]]) -> list[list[int]]:  # @5
        m = len(grid)  # @6
        n = len(grid[0])  # @7
        dp = [[False] * n for _ in range(m)]  # @8
        for i in range(m - 1, -1, -1):  # @9
            for j in range(n - 1, -1, -1):  # @10
                if grid[i][j] == 1:  # @11
                    continue  # @12
                down = i + 1 < m and dp[i + 1][j]  # @14
                right = j + 1 < n and dp[i][j + 1]  # @15
                dp[i][j] = i == m - 1 and j == n - 1 or down or right  # @16
        path = []  # @19
        if not dp[0][0]:  # @20
            return path  # @21
        row = 0  # @23
        col = 0  # @24
        path.append([row, col])  # @25
        while row < m - 1 or col < n - 1:  # @26
            if row + 1 < m and dp[row + 1][col]:  # @27
                row += 1  # @28
            else:  # @29
                col += 1  # @30
            path.append([row, col])  # @32
        return path  # @34
# %%
def solve(data, s):
    grid = data.grid()
    data.check(1 <= len(grid) and len(grid) <= 8, "矩阵行数超出范围。")
    for rowCheck in grid:
        data.check(1 <= len(rowCheck) and len(rowCheck) <= 8, "矩阵列数超出范围。")
        for cell in rowCheck:
            data.check(0 <= cell and cell <= 1, "请检查矩阵中的值。")
    return s.pathWithObstacles(grid)
