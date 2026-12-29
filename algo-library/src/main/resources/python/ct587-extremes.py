class Solution:  # @4 封装本题解法。
    def maxProductPath(self, grid: list[list[int]]) -> int:  # @5
        m, n = len(grid), len(grid[0])  # @6
        lo, hi = [0] * n, [0] * n  # @7
        for i in range(m):  # @8
            for j in range(n):  # @9
                a, b = 1, 1  # @10
                if i > 0:  # @11
                    a = lo[j]  # @12
                    b = hi[j]  # @13
                if j > 0:  # @15
                    a = lo[j - 1] if i == 0 else min(a, lo[j - 1])  # @16
                    b = hi[j - 1] if i == 0 else max(b, hi[j - 1])  # @17
                x, y = a * grid[i][j], b * grid[i][j]  # @19
                lo[j] = min(x, y)  # @20
                hi[j] = max(x, y)  # @21
        best = hi[n - 1]  # @24
        return -1 if best < 0 else best % 1000000007  # @25
# %%
def solve(data, s):
    a = data.grid()
    data.range(len(a),1,6)
    data.range(len(a[0]),1,6)
    for row in a:
        for v in row:
            data.range(v,-9,9)
    return s.maxProductPath(a)
