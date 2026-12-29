class Solution:  # @4 封装本题解法。
    def kInversePairs(self, n: int, k: int) -> int:  # @5
        mod = 1000000007  # @6
        if k > n * (n - 1) // 2:  # @7
            return 0  # @8
        dp = [[0] * (k + 1) for _ in range(n + 1)]  # @10
        dp[0][0] = 1  # @11
        for i in range(1, n + 1):  # @12
            for j in range(k + 1):  # @13
                for add in range(min(i, j + 1)):  # @14
                    dp[i][j] = (dp[i][j] + dp[i-1][j-add]) % mod  # @15
        return dp[n][k]  # @19
# %%
def solve(data, s):
    n = data.range(data.num(),1,18)
    return s.kInversePairs(n,data.range(data.num(),0,100))
