class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def maxProfit(self, prices: list[int]) -> int:  # @5
        n = len(prices)  # @6
        if n == 0:  # @7
            return 0  # @8
        cash = [0] * n  # @10
        hold = [0] * n  # @11
        hold[0] = -prices[0]  # @12
        for i in range(1, n):  # @13
            available = cash[i - 2] if i >= 2 else 0  # @14
            cash[i] = max(cash[i - 1], hold[i - 1] + prices[i])  # @15
            hold[i] = max(hold[i - 1], available - prices[i])  # @16
        return cash[n - 1]  # @18
# %%
def solve(data, s):
    prices = data.ints()
    data.check(0 <= len(prices) and len(prices) <= 60, "prices 长度应在 0 到 60 之间。")
    for item in prices:
        data.check(0 <= item and item <= 10000000, "prices 每个值应在 0 至 10000000 之间。")
    return s.maxProfit(prices)
