class Solution:  # @4 把解法和辅助方法放在同一类中。
    def lengthOfLIS(self, a: list[int]) -> int:  # @5
        dp = [0] * len(a)  # @6
        best = 0  # @7
        for i in range(len(a)):  # @8
            dp[i] = 1  # @9
            for j in range(i):  # @10
                if a[j] < a[i]:  # @11
                    dp[i] = max(dp[i], dp[j] + 1)  # @12
            best = max(best, dp[i])  # @15
        return best  # @17
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) <= 60, '最多演示 60 个值')
    return s.lengthOfLIS(a)
