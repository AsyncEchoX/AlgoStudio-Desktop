class Solution:  # @4 把解法和辅助方法放在同一类中。
    def maxProfit(self, prices: list[int], fee: int) -> int:  # @5
        if len(prices) == 0:  # @6
            return 0  # @7
        cash, hold = 0, -prices[0]  # @9
        for i in range(1, len(prices)):  # @10
            old = cash  # @11
            sale = hold + prices[i] - fee  # @12
            cash = max(old, sale)  # @13
            hold = max(hold, old - prices[i])  # @14
        return cash  # @16
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) <= 60, '最多演示 60 天')
    for p in a:
        data.range(p, 0, 10000000)
    return s.maxProfit(a, data.range(data.num(), 0, 10000000))
