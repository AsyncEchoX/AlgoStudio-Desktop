class Solution:  # @4 封装解法，每次处理一组独立输入。
    def minTotalDistance(self, grid: list[list[int]]) -> int:  # @5
        m = len(grid)  # @6
        n = len(grid[0])  # @7
        total = 0  # @8
        row = [0] * (m)  # @9
        col = [0] * (n)  # @10
        people = 0  # @11
        for r in range(0, m):  # @12
            for c in range(0, n):  # @13
                row[r] += grid[r][c]  # @14
                col[c] += grid[r][c]  # @15
                people += grid[r][c]  # @16
        for d in range(0, 2):  # @19
            counts = row if d == 0 else col  # @20
            size = len(counts)  # @21
            cost = 0  # @22
            for i in range(0, size):  # @23
                cost += i * counts[i]  # @24
            best = cost  # @26
            left = 0  # @27
            for i in range(1, size):  # @28
                left += counts[i - 1]  # @29
                cost += left - (people - left)  # @30
                best = min(best, cost)  # @31
            total += best  # @33
        return total  # @35
# %%
def solve(data, s):
    a = data.grid()
    data.check(1 <= len(a) <= 8 and len(a[0]) <= 8, "网格尺寸无效。")
    for row in a:
        for x in row:
            data.range(x, 0, 1)
    data.check(any(map(any,a)),"缺少居民。")
    return s.minTotalDistance(a)
