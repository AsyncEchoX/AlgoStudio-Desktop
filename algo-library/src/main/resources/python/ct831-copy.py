class Solution:  # @4 封装解法，每次处理一组独立输入。
    def transpose(self, grid: list[list[int]]) -> list[list[int]]:  # @5
        m = len(grid)  # @6
        n = len(grid[0])  # @7
        out = [[0] * (m) for _ in range(n)]  # @8
        for r in range(0, m):  # @9
            for c in range(0, n):  # @10
                out[c][r] = grid[r][c]  # @11
        return out  # @14
# %%
def solve(data, s):
    a = data.grid()
    data.check(1 <= len(a) <= 8 and len(a[0]) <= 8, "网格尺寸无效。")
    for row in a:
        for x in row:
            data.range(x, -2147483648, 2147483647)
    return s.transpose(a)
