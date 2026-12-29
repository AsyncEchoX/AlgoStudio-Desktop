class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def closedIsland(self, grid: list[list[int]]) -> int:  # @5
        m = len(grid)  # @6
        n = len(grid[0])  # @7
        dirs = [1, 0, -1, 0, 1]  # @8
        for r in range(m):  # @9
            for c in range(n):  # @10
                boundary = r == 0 or c == 0 or r == m - 1 or c == n - 1  # @11
                if boundary and grid[r][c] == 0:  # @12
                    self.flood(grid, r, c, dirs)  # @13
        count = 0  # @17
        for r in range(1, m - 1):  # @18
            for c in range(1, n - 1):  # @19
                if grid[r][c] == 0:  # @20
                    count += 1  # @21
                    self.flood(grid, r, c, dirs)  # @22
        return count  # @26

    def flood(self, grid: list[list[int]], r: int, c: int, dirs: list[int]) -> None:  # @29
        grid[r][c] = 1  # @30
        for d in range(4):  # @31
            x = r + dirs[d]  # @32
            y = c + dirs[d + 1]  # @33
            if (0 <= x and x < len(grid)) and (0 <= y and y < len(grid[0])) and grid[x][y] == 0:  # @34
                self.flood(grid, x, y, dirs)  # @35
        return  # @38
# %%
def solve(data, s):
    grid = data.grid()
    data.check(1 <= len(grid) and len(grid) <= 7, "矩阵行数超出范围。")
    for rowCheck in grid:
        data.check(1 <= len(rowCheck) and len(rowCheck) <= 7, "矩阵列数超出范围。")
        for cell in rowCheck:
            data.check(0 <= cell and cell <= 1, "请检查矩阵中的值。")
    return s.closedIsland(grid)
