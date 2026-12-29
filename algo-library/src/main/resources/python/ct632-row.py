class Solution:  # @4 封装本题解法。
    def maxValue(self, grid: list[list[int]]) -> int:  # @5
        m = len(grid)  # @6
        n = len(grid[0])  # @7
        dp = [0] * (n + 1)  # @8
        for i in range(0, m):  # @9
            for j in range(1, n + 1):  # @10
                before = max(dp[j - 1], dp[j])  # @11
                dp[j] = before + grid[i][j - 1]  # @12
        return dp[n]  # @15
# %%
def solve(data, s):
    a = data.grid()
    data.range(len(a),1,6)
    data.range(len(a[0]),1,6)
    for row in a:
        for v in row:
            data.range(v,1,1000)
    return s.maxValue(a)
