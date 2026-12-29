class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def longestIncreasingPath(self, grid: list[list[int]]) -> int:  # @5
        memo = [[0] * (len(grid[0])) for _ in range(len(grid))]  # @6
        best = 0  # @7
        for i in range(len(grid)):  # @8
            for j in range(len(grid[0])):  # @9
                length = self.search(grid, i, j, memo)  # @10
                best = max(best, length)  # @11
        return best  # @14

    def search(self, grid: list[list[int]], i: int, j: int, memo: list[list[int]]) -> int:  # @17
        if memo[i][j] > 0:  # @18
            return memo[i][j]  # @19
        delta = [-1, 0, 1, 0, -1]  # @21
        best = 1  # @22
        for k in range(4):  # @23
            r = i + delta[k]  # @24
            c = j + delta[k + 1]  # @25
            if (0 <= r and r < len(grid)) and (0 <= c and c < len(grid[0])) and grid[r][c] > grid[i][j]:  # @26
                length = self.search(grid, r, c, memo)  # @27
                best = max(best, 1 + length)  # @28
        memo[i][j] = best  # @31
        return best  # @32
# %%
def solve(data, s):
    grid = data.grid()
    data.check(1 <= len(grid) and len(grid) <= 7, "矩阵行数超出范围。")
    for rowCheck in grid:
        data.check(1 <= len(rowCheck) and len(rowCheck) <= 7, "矩阵列数超出范围。")
        for cell in rowCheck:
            data.check(-1000 <= cell and cell <= 1000, "请检查矩阵中的值。")
    return s.longestIncreasingPath(grid)
