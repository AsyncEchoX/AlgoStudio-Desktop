class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def maxProfit(self, prices: list[int], k: int) -> int:  # @5
        n = len(prices)  # @6
        if n == 0:  # @7
            return 0  # @8
        dp = [[0] * n for _ in range(k + 1)]  # @10
        for trade in range(1, k + 1):  # @11
            balance = -prices[0]  # @12
            for day in range(1, n):  # @13
                dp[trade][day] = max(dp[trade][day - 1], balance + prices[day])  # @14
                balance = max(balance, dp[trade - 1][day - 1] - prices[day])  # @15
        return dp[k][n - 1]  # @18
# %%
def solve(data, s):
    prices = data.ints()
    k = data.num()
    data.check(0 <= len(prices) and len(prices) <= 60, "prices 长度应在 0 到 60 之间。")
    for item in prices:
        data.check(0 <= item and item <= 10000000, "prices 每个值应在 0 至 10000000 之间。")
    data.check(0 <= k and k <= 10, "k 取值为 0 至 10。")
    return s.maxProfit(prices, k)
