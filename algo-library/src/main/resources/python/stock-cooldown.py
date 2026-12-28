class Solution:  # @4 把解法和辅助方法放在同一类中。
    def maxProfit(self, prices: list[int]) -> int:  # @5
        inf = (-2**31) // 2  # @6
        hold, sold, rest = inf, inf, 0  # @7
        for i in range(len(prices)):  # @8
            p = prices[i]  # @9
            nextHold = max(hold, rest - p)  # @10
            nextSold = inf if hold == inf else hold + p  # @11
            nextRest = max(rest, sold)  # @12
            hold, sold, rest = nextHold, nextSold, nextRest  # @13
        return max(sold, rest)  # @15
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) <= 60, '最多演示 60 天')
    for p in a:
        data.range(p, 0, 10000000)
    return s.maxProfit(a)
