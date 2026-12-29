class Solution:  # @4 封装解法，每次处理一组独立输入。
    def countServers(self, grid: list[list[int]]) -> int:  # @5
        m = len(grid)  # @6
        n = len(grid[0])  # @7
        total = 0  # @8
        row = [0] * (m)  # @9
        col = [0] * (n)  # @10
        for r in range(0, m):  # @11
            for c in range(0, n):  # @12
                row[r] += grid[r][c]  # @13
                col[c] += grid[r][c]  # @14
        for r in range(0, m):  # @17
            for c in range(0, n):  # @18
                if grid[r][c] == 1:  # @19
                    if row[r] > 1 or col[c] > 1:  # @20
                        total += 1  # @21
        return total  # @26
# %%
def solve(data, s):
    a = data.grid()
    data.check(1 <= len(a) <= 7 and len(a[0]) <= 7, "网格尺寸无效。")
    for row in a:
        for x in row:
            data.range(x, 0, 1)
    return s.countServers(a)
