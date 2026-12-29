class Solution:  # @4 封装本题解法。
    def matrixScore(self, grid: list[list[int]]) -> int:  # @5
        m = len(grid)  # @6
        n = len(grid[0])  # @7
        score = 0  # @8
        for j in range(0, n):  # @9
            ones = 0  # @10
            for i in range(0, m):  # @11
                if grid[i][j] == grid[i][0]:  # @12
                    ones += 1  # @13
            take = max(ones, m - ones)  # @16
            score = 2 * score + take  # @17
        return score  # @19
# %%
def solve(data, s):
    a = data.grid()
    data.range(len(a),1,8)
    data.range(len(a[0]),1,16)
    for row in a:
        for v in row:
            data.range(v,0,1)
    return s.matrixScore(a)
