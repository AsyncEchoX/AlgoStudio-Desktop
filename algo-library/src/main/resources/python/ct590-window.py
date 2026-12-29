class Solution:  # @4 封装本题解法。
    def kInversePairs(self, n: int, k: int) -> int:  # @5
        mod = 1000000007  # @6
        if k > n * (n - 1) // 2:  # @7
            return 0  # @8
        prev = [0] * (k + 1)  # @10
        prev[0] = 1  # @11
        for i in range(1, n + 1):  # @12
            next = [0] * (k + 1)  # @13
            sum = 0  # @14
            for j in range(k + 1):  # @15
                sum = (sum + prev[j]) % mod  # @16
                if j >= i:  # @17
                    sum = (sum - prev[j - i] + mod) % mod  # @18
                next[j] = sum  # @20
            prev = next  # @22
        return prev[k]  # @24
# %%
def solve(data, s):
    n = data.range(data.num(),1,18)
    return s.kInversePairs(n,data.range(data.num(),0,100))
