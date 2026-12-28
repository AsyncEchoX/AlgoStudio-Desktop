class Solution:  # @4 把解法和辅助方法放在同一类中。
    def maxProfit(self, prices: list[int]) -> int:  # @5
        if len(prices) == 0:  # @6
            return 0  # @7
        buy1, buy2 = -prices[0], -prices[0]  # @9
        sell1, sell2 = 0, 0  # @10
        for i in range(1, len(prices)):  # @11
            p = prices[i]  # @12
            sell2 = max(sell2, buy2 + p)  # @13
            buy2 = max(buy2, sell1 - p)  # @14
            sell1 = max(sell1, buy1 + p)  # @15
            buy1 = max(buy1, -p)  # @16
        return sell2  # @18
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) <= 60, '最多演示 60 天')
    for p in a:
        data.range(p, 0, 10000000)
    return s.maxProfit(a)
