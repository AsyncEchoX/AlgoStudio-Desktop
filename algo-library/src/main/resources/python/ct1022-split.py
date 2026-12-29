class Solution:  # @4 封装本题解法。
    def numberOfWays(self, numPeople: int) -> int:  # @5
        mod = 1000000007  # @6
        pairs = numPeople // 2  # @7
        dp = [0] * (pairs + 1)  # @8
        dp[0] = 1  # @9
        for i in range(1, pairs + 1):  # @10
            for left in range(0, i):  # @11
                right = i - 1 - left  # @12
                dp[i] = (dp[i] + dp[left] * dp[right]) % mod  # @13
        return dp[pairs]  # @16
# %%
def solve(data, s):
    a = data.range(data.num(),2,160)
    data.check(a%2==0,"人数必须为偶数。")
    return s.numberOfWays(a)
