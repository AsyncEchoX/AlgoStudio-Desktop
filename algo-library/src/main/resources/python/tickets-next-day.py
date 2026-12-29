class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def mincostTickets(self, days: list[int], costs: list[int]) -> int:  # @5
        durations = [1, 7, 30]  # @6
        n = len(days)  # @7
        dp = [0] * (n + 1)  # @8
        for i in range(n - 1, -1, -1):  # @9
            best = 1000000000  # @10
            for kind in range(3):  # @11
                until = days[i] + durations[kind]  # @12
                j = i + 1  # @13
                while j < n and days[j] < until:  # @14
                    j += 1  # @15
                best = min(best, costs[kind] + dp[j])  # @17
            dp[i] = best  # @19
        return dp[0]  # @21
# %%
def solve(data, s):
    days = data.ints()
    costs = data.ints()
    data.check(0 <= len(days) and len(days) <= 32, "days 长度应在 0 到 32 之间。")
    for item in days:
        data.check(1 <= item and item <= 365, "days 每个值应在 1 至 365 之间。")
    for z in range(1, len(days)):
        data.check(days[z - 1] < days[z], "输入需要严格递增。")
    data.check(3 <= len(costs) and len(costs) <= 3, "costs 长度应在 3 到 3 之间。")
    for item in costs:
        data.check(1 <= item and item <= 100000, "costs 每个值应在 1 至 100000 之间。")
    return s.mincostTickets(days, costs)
