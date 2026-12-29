class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def orangesRotting(self, grid: list[list[int]]) -> int:  # @5
        if len(grid) == 0:  # @6
            return 0  # @7
        rows = len(grid)  # @9
        cols = len(grid[0])  # @10
        minute = 0  # @11
        dr = [1, -1, 0, 0]  # @12
        dc = [0, 0, 1, -1]  # @13
        while True:  # @14
            changed = False  # @15
            for r in range(rows):  # @16
                for c in range(cols):  # @17
                    if grid[r][c] != 2 + minute:  # @18
                        continue  # @19
                    for k in range(4):  # @21
                        nr = r + dr[k]  # @22
                        nc = c + dc[k]  # @23
                        if (0 <= nr and nr < rows) and (0 <= nc and nc < cols) and grid[nr][nc] == 1:  # @24
                            grid[nr][nc] = 3 + minute  # @25
                            changed = True  # @26
            if not changed:  # @31
                break  # @32
            minute += 1  # @34
        for row in grid:  # @36
            for value in row:  # @37
                if value == 1:  # @38
                    return -1  # @39
        return minute  # @43
# %%
def solve(data, s):
    grid = data.grid()
    data.check(0 <= len(grid) and len(grid) <= 8, "矩阵行数超出范围。")
    for rowCheck in grid:
        data.check(1 <= len(rowCheck) and len(rowCheck) <= 8, "矩阵列数超出范围。")
        for cell in rowCheck:
            data.check(0 <= cell and cell <= 2, "请检查矩阵中的值。")
    return s.orangesRotting(grid)
