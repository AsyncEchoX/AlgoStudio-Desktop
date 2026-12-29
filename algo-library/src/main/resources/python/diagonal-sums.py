class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def findDiagonalOrder(self, grid: list[list[int]]) -> list[int]:  # @5
        m = len(grid)  # @6
        n = len(grid[0])  # @7
        ans = [0] * (m * n)  # @8
        pos = 0  # @9
        for total in range(m + n - 1):  # @10
            low = max(0, total - n + 1)  # @11
            high = min(total, m - 1)  # @12
            for k in range(high - low + 1):  # @13
                i = high - k if total % 2 == 0 else low + k  # @14
                j = total - i  # @15
                ans[pos] = grid[i][j]  # @16
                pos += 1  # @17
        return ans  # @20
# %%
def solve(data, s):
    grid = data.grid()
    data.check(1 <= len(grid) and len(grid) <= 8, "矩阵行数超出范围。")
    for rowCheck in grid:
        data.check(1 <= len(rowCheck) and len(rowCheck) <= 8, "矩阵列数超出范围。")
        for cell in rowCheck:
            data.check(-1000 <= cell and cell <= 1000, "请检查矩阵中的值。")
    return s.findDiagonalOrder(grid)
