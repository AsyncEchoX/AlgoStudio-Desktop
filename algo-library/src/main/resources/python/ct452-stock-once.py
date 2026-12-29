class Solution:  # @4 把解法和辅助方法放在同一类中。
    def maxProfit(self, prices: list[int]) -> int:  # @5
        if len(prices) < 2:  # @6
            return 0  # @7
        low, best = prices[0], 0  # @9
        for i in range(1, len(prices)):  # @10
            profit = prices[i] - low  # @11
            best = max(best, profit)  # @12
            low = min(low, prices[i])  # @13
        return best  # @15
# %%
def solve(data, s):
    a = data.ints()
    for x in a:
        data.check(x >= 0, '股价不能是负数')
    return s.maxProfit(a)
