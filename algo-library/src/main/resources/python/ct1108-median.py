class Solution:  # @4 封装解法，每次处理一组独立输入。
    def minTotalDistance(self, grid: list[list[int]]) -> int:  # @5
        m = len(grid)  # @6
        n = len(grid[0])  # @7
        total = 0  # @8
        rows = []  # @9
        for r in range(0, m):  # @10
            for c in range(0, n):  # @11
                if grid[r][c] == 1:  # @12
                    rows.append(r)  # @13
        cols = []  # @17
        for c in range(0, n):  # @18
            for r in range(0, m):  # @19
                if grid[r][c] == 1:  # @20
                    cols.append(c)  # @21
        size = len(rows)  # @25
        pairs = size // 2  # @26
        for i in range(0, pairs):  # @27
            j = size - 1 - i  # @28
            total += rows[j] - rows[i]  # @29
            total += cols[j] - cols[i]  # @30
        return total  # @32
# %%
def solve(data, s):
    a = data.grid()
    data.check(1 <= len(a) <= 8 and len(a[0]) <= 8, "网格尺寸无效。")
    for row in a:
        for x in row:
            data.range(x, 0, 1)
    data.check(any(map(any,a)),"缺少居民。")
    return s.minTotalDistance(a)
