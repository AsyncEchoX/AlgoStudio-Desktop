class Solution:  # @4 封装本题解法。
    def matrixScore(self, grid: list[list[int]]) -> int:  # @5
        m = len(grid)  # @6
        n = len(grid[0])  # @7
        size = 1 << m  # @8
        best = 0  # @9
        for mask in range(0, size):  # @10
            score = 0  # @11
            for j in range(0, n):  # @12
                ones = 0  # @13
                for i in range(0, m):  # @14
                    flip = (mask >> i) & 1  # @15
                    ones += grid[i][j] ^ flip  # @16
                weight = 1 << (n - 1 - j)  # @18
                score += max(ones, m - ones) * weight  # @19
            best = max(best, score)  # @21
        return best  # @23
# %%
def solve(data, s):
    a = data.grid()
    data.range(len(a),1,8)
    data.range(len(a[0]),1,16)
    for row in a:
        for v in row:
            data.range(v,0,1)
    return s.matrixScore(a)
