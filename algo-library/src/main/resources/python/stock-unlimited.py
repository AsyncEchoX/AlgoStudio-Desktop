class Solution:  # @4 把解法和辅助方法放在同一类中。
    def maxProfit(self, prices: list[int]) -> int:  # @5
        if len(prices) == 0:  # @6
            return 0  # @7
        cash, hold = 0, -prices[0]  # @9
        for i in range(1, len(prices)):  # @10
            p = prices[i]  # @11
            nextCash = max(cash, hold + p)  # @12
            nextHold = max(hold, cash - p)  # @13
            cash = nextCash  # @14
            hold = nextHold  # @15
        return cash  # @17
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) <= 60, '最多演示 60 天')
    for p in a:
        data.range(p, 0, 10000000)
    return s.maxProfit(a)
