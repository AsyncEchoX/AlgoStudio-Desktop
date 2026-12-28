class Solution:  # @4 把解法和辅助方法放在同一类中。
    def uniquePaths(self, m: int, n: int) -> int:  # @5
        rows, cols = max(m, n), min(m, n)  # @6
        dp = [0] * cols  # @7
        dp[:] = [1] * len(dp)  # @8
        for i in range(1, rows):  # @9
            for j in range(1, cols):  # @10
                dp[j] += dp[j - 1]  # @11
        return dp[cols - 1]  # @14
# %%
def solve(data, s):
    return s.uniquePaths(data.range(data.num(), 1, 17), data.range(data.num(), 1, 17))
