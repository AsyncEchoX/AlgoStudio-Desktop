class Solution:  # @4 封装解法，每次处理一组独立输入。
    def maxIncreaseKeepingSkyline(self, grid: list[list[int]]) -> int:  # @5
        m = len(grid)  # @6
        n = len(grid[0])  # @7
        row = [0] * (m)  # @8
        col = [0] * (n)  # @9
        for r in range(0, m):  # @10
            for c in range(0, n):  # @11
                row[r] = max(row[r], grid[r][c])  # @12
                col[c] = max(col[c], grid[r][c])  # @13
        total = 0  # @16
        for r in range(0, m):  # @17
            for c in range(0, n):  # @18
                cap = min(row[r], col[c])  # @19
                total += cap - grid[r][c]  # @20
        return total  # @23
# %%
def solve(data, s):
    a = data.grid()
    data.check(1 <= len(a) <= 8 and len(a[0]) <= 8 and len(a) == len(a[0]), "网格尺寸无效。")
    for row in a:
        for x in row:
            data.range(x, 0, 100)
    return s.maxIncreaseKeepingSkyline(a)
