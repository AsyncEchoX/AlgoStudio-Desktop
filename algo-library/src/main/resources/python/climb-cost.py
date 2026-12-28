class Solution:  # @4 把解法和辅助方法放在同一类中。
    def minCostClimbingStairs(self, cost: list[int]) -> int:  # @5
        n = len(cost)  # @6
        dp = [0] * (n + 1)  # @7
        for i in range(2, n + 1):  # @8
            one = dp[i - 1] + cost[i - 1]  # @9
            two = dp[i - 2] + cost[i - 2]  # @10
            dp[i] = min(one, two)  # @11
        return dp[n]  # @13
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) <= 60, '最多 60 个收费台阶')
    for x in a:
        data.range(x, 0, 10000000)
    return s.minCostClimbingStairs(a)
