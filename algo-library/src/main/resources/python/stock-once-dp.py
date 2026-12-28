class Solution:  # @4 把解法和辅助方法放在同一类中。
    def maxProfit(self, prices: list[int]) -> int:  # @5
        cash, hold = 0, (-2**31)  # @6
        for i in range(len(prices)):  # @7
            p = prices[i]  # @8
            cash = max(cash, hold + p)  # @9
            hold = max(hold, -p)  # @10
        return cash  # @12
# %%
def solve(data, s):
    a = data.ints()
    for x in a:
        data.check(x >= 0, '股价不能是负数')
    return s.maxProfit(a)
