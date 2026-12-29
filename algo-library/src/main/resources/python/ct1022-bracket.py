class Solution:  # @4 封装本题解法。
    def numberOfWays(self, numPeople: int) -> int:  # @5
        mod = 1000000007  # @6
        dp = [0] * (numPeople + 1)  # @7
        dp[0] = 1  # @8
        for i in range(0, numPeople):  # @9
            next = [0] * (numPeople + 1)  # @10
            for h in range(0, i + 1):  # @11
                next[h + 1] = (next[h + 1] + dp[h]) % mod  # @12
                if h > 0:  # @13
                    next[h - 1] = (next[h - 1] + dp[h]) % mod  # @14
            dp = next  # @17
        return dp[0]  # @19
# %%
def solve(data, s):
    a = data.range(data.num(),2,160)
    data.check(a%2==0,"人数必须为偶数。")
    return s.numberOfWays(a)
