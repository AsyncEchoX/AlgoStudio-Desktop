class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def pathWithObstacles(self, grid: list[list[int]]) -> list[list[int]]:  # @5
        blocked = [[False] * (len(grid[0])) for _ in range(len(grid))]  # @6
        path = []  # @7
        ok = self.walk(grid, 0, 0, blocked, path)  # @8
        return path  # @9

    def walk(self, grid: list[list[int]], row: int, col: int, blocked: list[list[bool]], path: list[list[int]]) -> bool:  # @12
        if row == len(grid) or col == len(grid[0]) or grid[row][col] == 1 or blocked[row][col]:  # @13
            return False  # @14
        path.append([row, col])  # @16
        if row == len(grid) - 1 and col == len(grid[0]) - 1:  # @17
            return True  # @18
        down = self.walk(grid, row + 1, col, blocked, path)  # @20
        if down:  # @21
            return True  # @22
        right = self.walk(grid, row, col + 1, blocked, path)  # @24
        if right:  # @25
            return True  # @26
        path.pop()  # @28
        blocked[row][col] = True  # @29
        return False  # @30
# %%
def solve(data, s):
    grid = data.grid()
    data.check(1 <= len(grid) and len(grid) <= 8, "矩阵行数超出范围。")
    for rowCheck in grid:
        data.check(1 <= len(rowCheck) and len(rowCheck) <= 8, "矩阵列数超出范围。")
        for cell in rowCheck:
            data.check(0 <= cell and cell <= 1, "请检查矩阵中的值。")
    return s.pathWithObstacles(grid)
