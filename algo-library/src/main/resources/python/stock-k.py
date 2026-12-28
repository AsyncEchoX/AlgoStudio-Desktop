class Solution:  # @4 把解法和辅助方法放在同一类中。
    def maxProfit(self, k: int, prices: list[int]) -> int:  # @5
        cash = [0] * (k + 1)  # @6
        hold = [0] * (k + 1)  # @7
        hold[:] = [(-2**31) // 2] * len(hold)  # @8 用足够小的数表示尚未持股的不可达状态。
        for i in range(len(prices)):  # @9
            p = prices[i]  # @10
            for j in range(k, 0, -1):  # @11
                cash[j] = max(cash[j], hold[j] + p)  # @12
                hold[j] = max(hold[j], cash[j - 1] - p)  # @13
        return cash[k]  # @16
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) <= 60, '最多演示 60 天')
    for p in a:
        data.range(p, 0, 10000000)
    return s.maxProfit(data.range(data.num(), 0, 10), a)
