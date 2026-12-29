class Solution:  # @4 封装本题解法。
    def numOfArrays(self, n: int, m: int, k: int) -> int:  # @5
        mod = 1000000007  # @6
        dp = [[0] * (k + 1) for _ in range(n + 1)]  # @7
        dp[0][0] = 1  # @8
        for v in range(1, m + 1):  # @9
            power = [0] * (n + 1)  # @10
            power[0] = 1  # @11
            for j in range(1, n + 1):  # @12
                power[j] = power[j - 1] * v % mod  # @13
            next = [[0] * (k + 1) for _ in range(n + 1)]  # @15
            next[0][0] = 1  # @16
            for size in range(1, n + 1):  # @17
                for c in range(1, k + 1):  # @18
                    count = dp[size][c]  # @19
                    for before in range(0, size):  # @20
                        after = size - 1 - before  # @21
                        count = (count + dp[before][c - 1] * power[after]) % mod  # @22
                    next[size][c] = count  # @24
            dp = next  # @27
        return dp[n][k]  # @29
# %%
def solve(data, s):
    a = data.range(data.num(),1,20)
    b = data.range(data.num(),1,20)
    c = data.range(data.num(),0,20)
    data.range(c,0,a)
    return s.numOfArrays(a, b, c)
