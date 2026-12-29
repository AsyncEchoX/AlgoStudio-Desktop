class Solution:  # @4 封装本题解法。
    def minSteps(self, n: int) -> int:  # @5
        dp = [0] * (n + 1)  # @6
        for i in range(2, n + 1):  # @7
            dp[i] = i  # @8
        for j in range(2, n):  # @10
            for i in range(2 * j, n + 1, j):  # @11
                factor = i // j  # @12
                candidate = dp[j] + factor  # @13
                if candidate < dp[i]:  # @14
                    dp[i] = candidate  # @15
        return dp[n]  # @19
# %%
def solve(data, s):
    a = data.range(data.num(),1,1000)
    return s.minSteps(a)
