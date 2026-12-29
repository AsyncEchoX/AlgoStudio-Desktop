class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def trapRainWater(self, grid: list[list[int]]) -> int:  # @5
        m = len(grid)  # @6
        n = len(grid[0])  # @7
        level = [[0] * n for _ in range(m)]  # @8
        for i in range(m):  # @9
            for j in range(n):  # @10
                level[i][j] = grid[i][j]  # @11
                if i > 0 and i < m - 1 and j > 0 and j < n - 1:  # @12
                    level[i][j] = 20000  # @13
        changed = True  # @17
        while changed:  # @18
            changed = False  # @19
            for i in range(1, m - 1):  # @20
                for j in range(1, n - 1):  # @21
                    a = min(level[i - 1][j], level[i + 1][j])  # @22
                    b = min(level[i][j - 1], level[i][j + 1])  # @23
                    limit = max(grid[i][j], min(a, b))  # @24
                    if limit < level[i][j]:  # @25
                        level[i][j] = limit  # @26
                        changed = True  # @27
        water = 0  # @32
        for i in range(m):  # @33
            for j in range(n):  # @34
                water += level[i][j] - grid[i][j]  # @35
        return water  # @38
# %%
def solve(data, s):
    grid = data.grid()
    data.check(1 <= len(grid) and len(grid) <= 7, "矩阵行数超出范围。")
    for rowCheck in grid:
        data.check(1 <= len(rowCheck) and len(rowCheck) <= 7, "矩阵列数超出范围。")
        for cell in rowCheck:
            data.check(0 <= cell and cell <= 20000, "请检查矩阵中的值。")
    return s.trapRainWater(grid)
