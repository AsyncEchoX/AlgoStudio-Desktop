class Solution:  # @4 封装解法，每次处理一组独立输入。
    def countServers(self, grid: list[list[int]]) -> int:  # @5
        m = len(grid)  # @6
        n = len(grid[0])  # @7
        total = 0  # @8
        for r in range(0, m):  # @9
            for c in range(0, n):  # @10
                if grid[r][c] == 1:  # @11
                    found = False  # @12
                    for j in range(0, n):  # @13
                        if j != c and grid[r][j] == 1:  # @14
                            found = True  # @15
                    for i in range(0, m):  # @18
                        if i != r and grid[i][c] == 1:  # @19
                            found = True  # @20
                    if found:  # @23
                        total += 1  # @24
        return total  # @29
# %%
def solve(data, s):
    a = data.grid()
    data.check(1 <= len(a) <= 7 and len(a[0]) <= 7, "网格尺寸无效。")
    for row in a:
        for x in row:
            data.range(x, 0, 1)
    return s.countServers(a)
