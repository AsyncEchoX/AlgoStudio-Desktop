class Solution:  # @4 封装解法，每次处理一组独立输入。
    def maxIncreaseKeepingSkyline(self, grid: list[list[int]]) -> int:  # @5
        m = len(grid)  # @6
        n = len(grid[0])  # @7
        total = 0  # @8
        for r in range(0, m):  # @9
            for c in range(0, n):  # @10
                highRow = 0  # @11
                highCol = 0  # @12
                for i in range(0, n):  # @13
                    highRow = max(highRow, grid[r][i])  # @14
                    highCol = max(highCol, grid[i][c])  # @15
                cap = min(highRow, highCol)  # @17
                total += cap - grid[r][c]  # @18
        return total  # @21
# %%
def solve(data, s):
    a = data.grid()
    data.check(1 <= len(a) <= 8 and len(a[0]) <= 8 and len(a) == len(a[0]), "网格尺寸无效。")
    for row in a:
        for x in row:
            data.range(x, 0, 100)
    return s.maxIncreaseKeepingSkyline(a)
