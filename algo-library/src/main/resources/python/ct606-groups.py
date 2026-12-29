class Solution:  # @4 封装本题解法。
    def largestSumOfAverages(self, nums: list[int], k: int) -> float:  # @5
        n = len(nums)  # @6
        prefix = [0.0] * (n + 1)  # @7
        dp = [[0.0] * (n + 1) for _ in range(k + 1)]  # @8
        for i in range(1, n + 1):  # @9
            prefix[i] = prefix[i - 1] + nums[i - 1]  # @10
            dp[1][i] = prefix[i] / i  # @11
        for g in range(2, k + 1):  # @13
            for i in range(g, n + 1):  # @14
                for j in range(g - 1, i):  # @15
                    score = dp[g - 1][j] + (prefix[i] - prefix[j]) / (i - j)  # @16
                    dp[g][i] = max(dp[g][i], score)  # @17
        return dp[k][n]  # @21
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,10)
    for z in a:
        data.range(z,1,10000)
    b = data.range(data.num(),1,10)
    data.range(b,1,len(a))
    return s.largestSumOfAverages(a, b)
