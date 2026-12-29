class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def numDistinctIslands(self, grid: list[list[int]]) -> int:  # @5
        shapes = set()  # @6
        dirs = [1, 0, -1, 0, 1]  # @7
        for r in range(len(grid)):  # @8
            for c in range(len(grid[0])):  # @9
                if grid[r][c] == 1:  # @10
                    code = []  # @11
                    self.explore(grid, r, c, dirs, code)  # @12
                    shapes.add(''.join(code))  # @13
        return len(shapes)  # @17

    def explore(self, grid: list[list[int]], r: int, c: int, dirs: list[int], code: list[str]) -> None:  # @20
        grid[r][c] = 0  # @21
        for d in range(4):  # @22
            x = r + dirs[d]  # @23
            y = c + dirs[d + 1]  # @24
            if (0 <= x and x < len(grid)) and (0 <= y and y < len(grid[0])) and grid[x][y] == 1:  # @25
                code.append(chr(ord('0') + d))  # @26
                self.explore(grid, x, y, dirs, code)  # @27
        code.append('B')  # @30
        return  # @31
# %%
def solve(data, s):
    grid = data.grid()
    data.check(1 <= len(grid) and len(grid) <= 7, "矩阵行数超出范围。")
    for rowCheck in grid:
        data.check(1 <= len(rowCheck) and len(rowCheck) <= 7, "矩阵列数超出范围。")
        for cell in rowCheck:
            data.check(0 <= cell and cell <= 1, "请检查矩阵中的值。")
    return s.numDistinctIslands(grid)
