class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def returnWays(self, n: int) -> int:  # @5
        dp = [0] * 10  # @6
        dp[0] = 1  # @7
        if n % 2 == 1:  # @8
            return 0  # @9
        for step in range(n):  # @11
            following = [0] * 10  # @12
            for i in range(10):  # @13
                left = (i + 9) % 10  # @14
                right = (i + 1) % 10  # @15
                following[i] = dp[left] + dp[right]  # @16
            dp = following  # @18
        return dp[0]  # @20
# %%
def solve(data, s):
    n = data.num()
    data.check(0 <= n and n <= 50, "n 取值为 0 至 50。")
    return s.returnWays(n)
