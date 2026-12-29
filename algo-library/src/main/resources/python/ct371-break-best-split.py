class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def integerBreak(self, n: int) -> int:  # @5
        dp = [0] * (n + 1)  # @6
        for i in range(2, n + 1):  # @7
            for j in range(1, i):  # @8
                candidate = j * max(i - j, dp[i - j])  # @9
                dp[i] = max(dp[i], candidate)  # @10
        return dp[n]  # @13
# %%
def solve(data, s):
    n = data.num()
    data.check(2 <= n and n <= 58, "n 取值为 2 至 58。")
    return s.integerBreak(n)
