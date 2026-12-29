class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def maxProfit(self, prices: list[int]) -> int:  # @5
        n = len(prices)  # @6
        if n == 0:  # @7
            return 0  # @8
        best = [0] * n  # @10
        low = prices[0]  # @11
        for i in range(1, n):  # @12
            low = min(low, prices[i])  # @13
            best[i] = max(best[i - 1], prices[i] - low)  # @14
        high = prices[n - 1]  # @16
        tail = 0  # @17
        ans = 0  # @18
        for i in range(n - 1, -1, -1):  # @19
            high = max(high, prices[i])  # @20
            tail = max(tail, high - prices[i])  # @21
            ans = max(ans, best[i] + tail)  # @22
        return ans  # @24
# %%
def solve(data, s):
    prices = data.ints()
    data.check(0 <= len(prices) and len(prices) <= 60, "prices 长度应在 0 到 60 之间。")
    for item in prices:
        data.check(0 <= item and item <= 10000000, "prices 每个值应在 0 至 10000000 之间。")
    return s.maxProfit(prices)
