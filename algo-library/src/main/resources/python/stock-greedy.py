class Solution:  # @4 把解法和辅助方法放在同一类中。
    def maxProfit(self, prices: list[int]) -> int:  # @5
        profit = 0  # @6
        for i in range(1, len(prices)):  # @7
            gain = prices[i] - prices[i - 1]  # @8
            if gain > 0:  # @9
                profit += gain  # @10
        return profit  # @13
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) <= 60, '最多演示 60 天')
    for p in a:
        data.range(p, 0, 10000000)
    return s.maxProfit(a)
