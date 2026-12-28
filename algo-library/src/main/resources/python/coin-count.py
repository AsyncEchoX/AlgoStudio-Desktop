class Solution:  # @4 把解法和辅助方法放在同一类中。
    def change(self, amount: int, coins: list[int]) -> int:  # @5
        dp = [0] * (amount + 1)  # @6
        dp[0] = 1  # @7
        for i in range(len(coins)):  # @8
            c = coins[i]  # @9
            for a in range(c, amount + 1):  # @10
                dp[a] += dp[a - c]  # @11
        return dp[amount]  # @14
# %%
def solve(data, s):
    coins = data.ints()
    amount = data.range(data.num(), 0, 60)
    data.check(len(coins) <= 10 and all(x > 0 for x in coins) and len(set(coins)) == len(coins), '请输入至多 10 种互不相同的正面额')
    return s.change(amount, coins)
