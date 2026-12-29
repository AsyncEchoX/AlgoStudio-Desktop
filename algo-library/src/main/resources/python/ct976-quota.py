class Solution:  # @4 封装本题解法。
    def twoCitySchedCost(self, costs: list[list[int]]) -> int:  # @5
        n = len(costs)  # @6
        half = n // 2  # @7
        dp = [0] * (half + 1)  # @8
        for j in range(1, half + 1):  # @9
            dp[j] = 1000000  # @10
        for i in range(0, n):  # @12
            for j in range(min(half, i + 1), 1 - 1, -1):  # @13
                toA = dp[j - 1] + costs[i][0]  # @14
                toB = dp[j] + costs[i][1]  # @15
                dp[j] = min(toA, toB)  # @16
            dp[0] += costs[i][1]  # @18
        return dp[half]  # @20
# %%
def solve(data, s):
    a = data.grid()
    data.range(len(a),1,32)
    data.range(len(a[0]),2,2)
    for row in a:
        for v in row:
            data.range(v,1,1000)
    data.check(len(a)%2==0,"人数为偶数。")
    return s.twoCitySchedCost(a)
