class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def shipWithinDays(self, weights: list[int], days: int) -> int:  # @5
        n = len(weights)  # @6
        prefix = [0] * (n + 1)  # @7
        dp = [[0] * (n + 1) for _ in range(days + 1)]  # @8
        for i in range(1, n + 1):  # @9
            prefix[i] = prefix[i - 1] + weights[i - 1]  # @10
            dp[1][i] = prefix[i]  # @11
        for day in range(2, days + 1):  # @13
            for i in range(day, n + 1):  # @14
                best = prefix[i]  # @15
                for cut in range(day - 1, i):  # @16
                    last = prefix[i] - prefix[cut]  # @17
                    best = min(best, max(dp[day - 1][cut], last))  # @18
                dp[day][i] = best  # @20
        return dp[days][n]  # @23
# %%
def solve(data, s):
    weights = data.ints()
    days = data.num()
    data.check(1 <= len(weights) and len(weights) <= 12, "weights 长度应在 1 到 12 之间。")
    for item in weights:
        data.check(1 <= item and item <= 1000000, "weights 每个值应在 1 至 1000000 之间。")
    data.check(1 <= days and days <= len(weights), "天数应在 1 与包裹数量之间。")
    return s.shipWithinDays(weights, days)
