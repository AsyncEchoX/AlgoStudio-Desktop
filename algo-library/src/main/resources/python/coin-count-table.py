class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def change(self, coins: list[int], amount: int) -> int:  # @5
        n = len(coins)  # @6
        dp = [[0] * (amount + 1) for _ in range(n + 1)]  # @7
        dp[0][0] = 1  # @8
        for i in range(1, n + 1):  # @9
            coin = coins[i - 1]  # @10
            for value in range(amount + 1):  # @11
                dp[i][value] = dp[i - 1][value]  # @12
                if value >= coin:  # @13
                    dp[i][value] += dp[i][value - coin]  # @14
        return dp[n][amount]  # @18
# %%
def solve(data, s):
    coins = data.ints()
    amount = data.num()
    data.check(0 <= len(coins) and len(coins) <= 10, "coins 长度应在 0 到 10 之间。")
    for item in coins:
        data.check(1 <= item and item <= 2147483647, "coins 每个值应在 1 至 2147483647 之间。")
    data.check(0 <= amount and amount <= 60, "amount 取值为 0 至 60。")
    return s.change(coins, amount)
