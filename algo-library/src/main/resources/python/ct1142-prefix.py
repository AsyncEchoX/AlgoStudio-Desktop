class Solution:  # @4 封装本题解法。
    def numOfArrays(self, n: int, m: int, k: int) -> int:  # @5
        mod = 1000000007  # @6
        dp = [[0] * (m + 1) for _ in range(k + 1)]  # @7
        dp[0][0] = 1  # @8
        for size in range(1, n + 1):  # @9
            next = [[0] * (m + 1) for _ in range(k + 1)]  # @10
            for c in range(1, k + 1):  # @11
                prefix = 0  # @12
                for v in range(1, m + 1):  # @13
                    prefix = (prefix + dp[c - 1][v - 1]) % mod  # @14
                    keep = dp[c][v] * v  # @15
                    next[c][v] = (keep + prefix) % mod  # @16
            dp = next  # @19
        total = 0  # @21
        for v in range(1, m + 1):  # @22
            total = (total + dp[k][v]) % mod  # @23
        return total  # @25
# %%
def solve(data, s):
    a = data.range(data.num(),1,20)
    b = data.range(data.num(),1,20)
    c = data.range(data.num(),0,20)
    data.range(c,0,a)
    return s.numOfArrays(a, b, c)
