class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def maxProfit(self, prices: list[int], fee: int) -> int:  # @5
        if len(prices) == 0:  # @6
            return 0  # @7
        cost = prices[0] + fee  # @9
        profit = 0  # @10
        for price in prices:  # @11
            if price + fee < cost:  # @12
                cost = price + fee  # @13
            if price > cost:  # @15
                profit += price - cost  # @16
                cost = price  # @17
        return profit  # @20
# %%
def solve(data, s):
    prices = data.ints()
    fee = data.num()
    data.check(0 <= len(prices) and len(prices) <= 60, "prices 长度应在 0 到 60 之间。")
    for item in prices:
        data.check(0 <= item and item <= 10000000, "prices 每个值应在 0 至 10000000 之间。")
    data.check(0 <= fee and fee <= 10000000, "fee 取值为 0 至 10000000。")
    return s.maxProfit(prices, fee)
