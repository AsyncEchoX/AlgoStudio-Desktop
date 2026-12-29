class Solution:  # @4 封装解法，每次处理一组独立输入。
    def countCornerRectangles(self, grid: list[list[int]]) -> int:  # @5
        m = len(grid)  # @6
        n = len(grid[0])  # @7
        total = 0  # @8
        for a in range(0, m):  # @9
            for b in range(a + 1, m):  # @10
                both = 0  # @11
                for c in range(0, n):  # @12
                    if grid[a][c] == 1 and grid[b][c] == 1:  # @13
                        both += 1  # @14
                total += both * (both - 1) // 2  # @17
        return total  # @20
# %%
def solve(data, s):
    a = data.grid()
    data.check(1 <= len(a) <= 7 and len(a[0]) <= 7, "网格尺寸无效。")
    for row in a:
        for x in row:
            data.range(x, 0, 1)
    return s.countCornerRectangles(a)
