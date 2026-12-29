class Solution:  # @4 封装本题解法。
    def maxValue(self, grid: list[list[int]]) -> int:  # @5
        m = len(grid)  # @6
        n = len(grid[0])  # @7
        steps = m + n - 2  # @8
        best = 0  # @9
        for mask in range(0, (1 << steps)):  # @10
            if mask.bit_count() == m - 1:  # @11
                r = 0  # @12
                c = 0  # @13
                sum = grid[0][0]  # @14
                for k in range(0, steps):  # @15
                    if (mask & (1 << k)) != 0:  # @16
                        r += 1  # @17
                    else:  # @18
                        c += 1  # @19
                    sum += grid[r][c]  # @21
                best = max(best, sum)  # @23
        return best  # @26
# %%
def solve(data, s):
    a = data.grid()
    data.range(len(a),1,6)
    data.range(len(a[0]),1,6)
    for row in a:
        for v in row:
            data.range(v,1,1000)
    return s.maxValue(a)
