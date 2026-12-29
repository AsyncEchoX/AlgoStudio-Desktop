class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def islandPerimeter(self, grid: list[list[int]]) -> int:  # @5
        m = len(grid)  # @6
        n = len(grid[0])  # @7
        dirs = [1, 0, -1, 0, 1]  # @8
        total = 0  # @9
        for r in range(m):  # @10
            for c in range(n):  # @11
                if grid[r][c] == 1:  # @12
                    for d in range(4):  # @13
                        x = r + dirs[d]  # @14
                        y = c + dirs[d + 1]  # @15
                        if x < 0 or x >= m or y < 0 or y >= n or grid[x][y] == 0:  # @16
                            total += 1  # @17
        return total  # @23
# %%
def solve(data, s):
    grid = data.grid()
    data.check(1 <= len(grid) and len(grid) <= 8, "矩阵行数超出范围。")
    for rowCheck in grid:
        data.check(1 <= len(rowCheck) and len(rowCheck) <= 8, "矩阵列数超出范围。")
        for cell in rowCheck:
            data.check(0 <= cell and cell <= 1, "请检查矩阵中的值。")
    return s.islandPerimeter(grid)
