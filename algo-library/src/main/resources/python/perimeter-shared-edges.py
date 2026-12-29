class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def islandPerimeter(self, grid: list[list[int]]) -> int:  # @5
        answer = 0  # @6
        for r in range(len(grid)):  # @7
            for c in range(len(grid[0])):  # @8
                if grid[r][c] == 0:  # @9
                    continue  # @10
                answer += 4  # @12
                if r > 0 and grid[r - 1][c] == 1:  # @13
                    answer -= 2  # @14
                if c > 0 and grid[r][c - 1] == 1:  # @16
                    answer -= 2  # @17
        return answer  # @21
# %%
def solve(data, s):
    grid = data.grid()
    data.check(1 <= len(grid) and len(grid) <= 8, "矩阵行数超出范围。")
    for rowCheck in grid:
        data.check(1 <= len(rowCheck) and len(rowCheck) <= 8, "矩阵列数超出范围。")
        for cell in rowCheck:
            data.check(0 <= cell and cell <= 1, "请检查矩阵中的值。")
    return s.islandPerimeter(grid)
