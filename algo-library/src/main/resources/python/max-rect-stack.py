class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def maximalRectangle(self, grid: list[list[str]]) -> int:  # @5
        if len(grid) == 0:  # @6
            return 0  # @7
        n = len(grid[0])  # @9
        height = [0] * (n + 1)  # @10
        best = 0  # @11
        for i in range(len(grid)):  # @12
            stack = []  # @13
            for j in range(n):  # @14
                height[j] = height[j] + 1 if grid[i][j] == '1' else 0  # @15
            for j in range(n + 1):  # @17
                while len(stack) > 0 and height[stack[-1]] > height[j]:  # @18
                    top = stack[-1]  # @19
                    stack.pop()  # @20
                    left = 0 if len(stack) == 0 else stack[-1] + 1  # @21
                    area = height[top] * (j - left)  # @22
                    best = max(best, area)  # @23
                stack.append(j)  # @25
        return best  # @28
# %%
def solve(data, s):
    grid = data.chars()
    data.check(len(grid) <= 10, "最多 10 行。")
    for rowCheck in grid:
        data.check(1 <= len(rowCheck) and len(rowCheck) <= 12, "每行 1 至 12 列。")
        for chIn in rowCheck:
            data.check(chIn == '0' or chIn == '1', "矩阵内只能使用 0 或 1。")
    return s.maximalRectangle(grid)
