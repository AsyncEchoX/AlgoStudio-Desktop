class Solution:  # @4 把解法和辅助方法放在同一类中。
    def coinChange(self, coins: list[int], amount: int) -> int:  # @5
        inf = amount + 1  # @6
        dp = [0] * (amount + 1)  # @7
        dp[:] = [inf] * len(dp)  # @8
        dp[0] = 0  # @9
        for coin in coins:  # @10
            for x in range(coin, amount + 1):  # @11
                take = dp[x - coin] + 1  # @12
                dp[x] = min(dp[x], take)  # @13
        return -1 if dp[amount] == inf else dp[amount]  # @16
# %%
def solve(data, s):
    coins = data.ints()
    amount = data.range(data.num(), 0, 60)
    data.check(len(coins) <= 10 and all(x > 0 for x in coins) and len(set(coins)) == len(coins), '请输入至多 10 种互不相同的正面额')
    return s.coinChange(coins, amount)
