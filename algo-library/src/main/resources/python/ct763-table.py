class Solution:  # @4 封装本题解法。
    def minCostII(self, costs: list[list[int]]) -> int:  # @5
        n = len(costs)  # @6
        k = len(costs[0])  # @7
        dp = [[0] * (k) for _ in range(n)]  # @8
        for j in range(0, k):  # @9
            dp[0][j] = costs[0][j]  # @10
        for i in range(1, n):  # @12
            for j in range(0, k):  # @13
                low = 1000000  # @14
                for prev in range(0, k):  # @15
                    if prev != j:  # @16
                        low = min(low, dp[i - 1][prev])  # @17
                dp[i][j] = low + costs[i][j]  # @20
        best = dp[n - 1][0]  # @23
        for j in range(1, k):  # @24
            best = min(best, dp[n - 1][j])  # @25
        return best  # @27
# %%
def solve(data, s):
    a = data.grid()
    data.range(len(a),1,16)
    data.range(len(a[0]),1,12)
    for row in a:
        for v in row:
            data.range(v,1,1000)
    data.check(len(a)==1 or len(a[0])>=2,"多栋房屋至少需要两种颜色。")
    return s.minCostII(a)
