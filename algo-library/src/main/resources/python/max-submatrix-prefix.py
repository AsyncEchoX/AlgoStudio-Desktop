class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def getMaxMatrix(self, grid: list[list[int]]) -> list[int]:  # @5
        m = len(grid)  # @6
        n = len(grid[0])  # @7
        prefix = [[0] * (n + 1) for _ in range(m + 1)]  # @8
        for i in range(m):  # @9
            for j in range(n):  # @10
                prefix[i + 1][j + 1] = grid[i][j] + prefix[i][j + 1] + prefix[i + 1][j] - prefix[i][j]  # @11
        best = grid[0][0]  # @14
        ans = [0, 0, 0, 0]  # @15
        for top in range(m):  # @16
            for left in range(n):  # @17
                for bottom in range(top, m):  # @18
                    for right in range(left, n):  # @19
                        total = prefix[bottom + 1][right + 1] - prefix[top][right + 1] - prefix[bottom + 1][left] + prefix[top][left]  # @20
                        if total > best:  # @21
                            best = total  # @22
                            ans = [top, left, bottom, right]  # @23
        return ans  # @29
# %%
def solve(data, s):
    grid = data.grid()
    data.check(1 <= len(grid) and len(grid) <= 7, "矩阵行数超出范围。")
    for rowCheck in grid:
        data.check(1 <= len(rowCheck) and len(rowCheck) <= 7, "矩阵列数超出范围。")
        for cell in rowCheck:
            data.check(-1000 <= cell and cell <= 1000, "请检查矩阵中的值。")
    return s.getMaxMatrix(grid)
