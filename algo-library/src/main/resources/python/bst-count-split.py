class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def numTrees(self, n: int) -> int:  # @5
        dp = [0] * (n + 1)  # @6
        dp[0] = 1  # @7
        for size in range(1, n + 1):  # @8
            for left in range(size):  # @9
                right = size - left - 1  # @10
                dp[size] += dp[left] * dp[right]  # @11
        return dp[n]  # @14
# %%
def solve(data, s):
    n = data.num()
    data.check(0 <= n and n <= 19, "n 取值为 0 至 19。")
    return s.numTrees(n)
