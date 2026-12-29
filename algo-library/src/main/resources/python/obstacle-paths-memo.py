class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def uniquePathsWithObstacles(self, grid: list[list[int]]) -> int:  # @5
        memo = [[0] * (len(grid[0])) for _ in range(len(grid))]  # @6
        for i in range(len(grid)):  # @7
            memo[i][:] = [-1] * len(memo[i])  # @8
        total = self.ways(grid, len(grid) - 1, len(grid[0]) - 1, memo)  # @10
        return total  # @11

    def ways(self, grid: list[list[int]], i: int, j: int, memo: list[list[int]]) -> int:  # @14
        if i < 0 or j < 0 or grid[i][j] == 1:  # @15
            return 0  # @16
        if i == 0 and j == 0:  # @18
            return 1  # @19
        if memo[i][j] >= 0:  # @21
            return memo[i][j]  # @22
        up = self.ways(grid, i - 1, j, memo)  # @24
        left = self.ways(grid, i, j - 1, memo)  # @25
        memo[i][j] = up + left  # @26
        return memo[i][j]  # @27
# %%
def solve(data, s):
    grid = data.grid()
    data.check(1 <= len(grid) and len(grid) <= 10, "矩阵行数超出范围。")
    for rowCheck in grid:
        data.check(1 <= len(rowCheck) and len(rowCheck) <= 10, "矩阵列数超出范围。")
        for cell in rowCheck:
            data.check(0 <= cell and cell <= 1, "请检查矩阵中的值。")
    return s.uniquePathsWithObstacles(grid)
