class Solution:  # @4 把解法和辅助方法放在同一类中。
    def maxProfit(self, prices: list[int]) -> int:  # @5
        best = 0  # @6
        for i in range(len(prices)):  # @7
            for j in range(i + 1, len(prices)):  # @8
                gain = prices[j] - prices[i]  # @9
                best = max(best, gain)  # @10
        return best  # @13
# %%
def solve(data, s):
    a = data.ints()
    for x in a:
        data.check(x >= 0, '股价不能是负数')
    return s.maxProfit(a)
