class Solution:  # @4 把解法和辅助方法放在同一类中。
    def climbStairs(self, n: int) -> int:  # @5
        dp = [0] * (n + 1)  # @6
        dp[0] = 1  # @7
        if n >= 1:  # @8
            dp[1] = dp[0]  # @9
        for i in range(2, n + 1):  # @11
            dp[i] = dp[i - 1] + dp[i - 2]  # @12
        return dp[n]  # @14
# %%
def solve(data, s):
    return s.climbStairs(data.range(data.num(), 0, 45))
