class Solution:  # @4 封装本题解法。
    def waysToChange(self, n: int) -> int:  # @5
        coins = [1, 5, 10, 25]  # @6
        dp = [0] * (n + 1)  # @7
        dp[0] = 1  # @8
        for coin in coins:  # @9
            for j in range(coin, n + 1):  # @10
                dp[j] = (dp[j] + dp[j - coin]) % 1000000007  # @11
        return dp[n]  # @14
# %%
def solve(data, s):
    return s.waysToChange(data.range(data.num(),0,300))
