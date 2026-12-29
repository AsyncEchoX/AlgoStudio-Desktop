class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def uniquePathsWithObstacles(self, grid: list[list[int]]) -> int:  # @5
        n = len(grid[0])  # @6
        dp = [0] * n  # @7
        dp[0] = 1  # @8
        for i in range(len(grid)):  # @9
            for j in range(n):  # @10
                if grid[i][j] == 1:  # @11
                    dp[j] = 0  # @12
                else:  # @13
                    if j > 0:  # @14
                        dp[j] += dp[j - 1]  # @15
        return dp[n - 1]  # @20
# %%
def solve(data, s):
    grid = data.grid()
    data.check(1 <= len(grid) and len(grid) <= 10, "矩阵行数超出范围。")
    for rowCheck in grid:
        data.check(1 <= len(rowCheck) and len(rowCheck) <= 10, "矩阵列数超出范围。")
        for cell in rowCheck:
            data.check(0 <= cell and cell <= 1, "请检查矩阵中的值。")
    return s.uniquePathsWithObstacles(grid)
