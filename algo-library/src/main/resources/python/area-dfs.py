class Solution:  # @4 把解法和辅助方法放在同一类中。
    def maxAreaOfIsland(self, a: list[list[int]]) -> int:  # @5
        best = 0  # @6
        for r in range(len(a)):  # @7
            for c in range(len(a[r])):  # @8
                if a[r][c] == 1:  # @9
                    area = self.flood(a, r, c)  # @10
                    best = max(best, area)  # @11
        return best  # @15

    def flood(self, a: list[list[int]], r: int, c: int) -> int:  # @17
        if r < 0 or r >= len(a) or c < 0 or c >= len(a[r]) or a[r][c] == 0:  # @18
            return 0  # @19
        a[r][c] = 0  # @21
        area = 1  # @22
        area += self.flood(a, r - 1, c)  # @23
        area += self.flood(a, r + 1, c)  # @24
        area += self.flood(a, r, c - 1)  # @25
        area += self.flood(a, r, c + 1)  # @26
        return area  # @27
# %%
def solve(data, s):
    a = data.grid()
    data.check(len(a) <= 16, '最多 16 行')
    for row in a:
        data.check(len(row) <= 16, '最多 16 列')
        for x in row:
            data.check(x == 0 or x == 1, '地图只允许填写 0 或 1')
    return s.maxAreaOfIsland(a)
