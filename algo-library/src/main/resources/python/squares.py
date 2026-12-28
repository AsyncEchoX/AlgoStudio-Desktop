class Solution:  # @4 把解法和辅助方法放在同一类中。
    def numSquares(self, n: int) -> int:  # @5
        dp = [0] * (n + 1)  # @6
        for i in range(1, n + 1):  # @7
            dp[i] = i  # @8
            j = 1  # @- 把右侧计算结果保存到 j。
            while j <= i // j:  # @9 j 不超过 i // j 时，当前平方数就不会大于 i。
                square = j * j  # @10
                candidate = dp[i - square] + 1  # @11
                dp[i] = min(dp[i], candidate)  # @12
                j += 1  # @- 更新 j，供下一步使用。
        return dp[n]  # @15
# %%
def solve(data, s):
    return s.numSquares(data.range(data.num(), 0, 80))
