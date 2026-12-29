class Solution:  # @4 封装本题解法。
    def stoneGameV(self, stoneValue: list[int]) -> int:  # @5
        n = len(stoneValue)  # @6
        sum = [0] * (n + 1)  # @7
        for i in range(0, n):  # @8
            sum[i + 1] = sum[i] + stoneValue[i]  # @9
        dp = [[0] * (n) for _ in range(n)]  # @11
        for size in range(2, n + 1):  # @12
            for l in range(0, n - size + 1):  # @13
                r = l + size - 1  # @14
                for p in range(l, r):  # @15
                    a = sum[p + 1] - sum[l]  # @16
                    b = sum[r + 1] - sum[p + 1]  # @17
                    if a <= b:  # @18
                        dp[l][r] = max(dp[l][r], a + dp[l][p])  # @19
                    if b <= a:  # @21
                        dp[l][r] = max(dp[l][r], b + dp[p + 1][r])  # @22
        return dp[0][n - 1]  # @27
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,40)
    for z in a:
        data.range(z,1,1000000)
    return s.stoneGameV(a)
