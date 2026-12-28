class Solution:  # @4 把解法和辅助方法放在同一类中。
    def uniquePaths(self, m: int, n: int) -> int:  # @5
        dp = [[0] * n for _ in range(m)]  # @6
        for r in range(m):  # @7
            for c in range(n):  # @8
                if r == 0 or c == 0:  # @9
                    dp[r][c] = 1  # @10
                else:  # @11
                    dp[r][c] = dp[r - 1][c] + dp[r][c - 1]  # @12
        return dp[m - 1][n - 1]  # @16
# %%
def solve(data, s):
    return s.uniquePaths(data.range(data.num(), 1, 17), data.range(data.num(), 1, 17))
