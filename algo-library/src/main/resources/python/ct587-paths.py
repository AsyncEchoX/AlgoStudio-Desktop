class Solution:  # @4 封装本题解法。
    def maxProductPath(self, grid: list[list[int]]) -> int:  # @5
        m, n = len(grid), len(grid[0])  # @6
        steps = m + n - 2  # @7
        best = -1  # @8
        for mask in range(1 << steps):  # @9
            if mask.bit_count() != m - 1:  # @10
                continue  # @11
            i, j = 0, 0  # @13
            product = grid[0][0]  # @14
            for k in range(steps):  # @15
                if mask & (1 << k):  # @16
                    i += 1  # @17
                else:  # @18
                    j += 1  # @19
                product *= grid[i][j]  # @21
            best = max(best, product)  # @23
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
