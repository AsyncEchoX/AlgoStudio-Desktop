class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def maximalRectangle(self, grid: list[list[str]]) -> int:  # @5
        if len(grid) == 0:  # @6
            return 0  # @7
        n = len(grid[0])  # @9
        height = [0] * n  # @10
        left = [0] * n  # @11
        right = [0] * n  # @12
        right[:] = [n] * len(right)  # @13
        best = 0  # @14
        for i in range(len(grid)):  # @15
            low = 0  # @16
            for j in range(n):  # @17
                if grid[i][j] == '1':  # @18
                    height[j] += 1  # @19
                    left[j] = max(left[j], low)  # @20
                else:  # @21
                    height[j] = 0  # @22
                    left[j] = 0  # @23
                    low = j + 1  # @24
            high = n  # @27
            for j in range(n - 1, -1, -1):  # @28
                if grid[i][j] == '1':  # @29
                    right[j] = min(right[j], high)  # @30
                    best = max(best, (right[j] - left[j]) * height[j])  # @31
                else:  # @32
                    high = j  # @33
                    right[j] = n  # @34
        return best  # @38
# %%
def solve(data, s):
    grid = data.chars()
    data.check(len(grid) <= 10, "最多 10 行。")
    for rowCheck in grid:
        data.check(1 <= len(rowCheck) and len(rowCheck) <= 12, "每行 1 至 12 列。")
        for chIn in rowCheck:
            data.check(chIn == '0' or chIn == '1', "矩阵内只能使用 0 或 1。")
    return s.maximalRectangle(grid)
