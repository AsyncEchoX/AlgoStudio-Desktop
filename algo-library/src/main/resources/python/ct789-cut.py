class Solution:  # @4 封装本题解法。
    def cuttingRope(self, n: int) -> int:  # @5
        mod = 1000000007  # @6
        if n <= 3:  # @7
            return n - 1  # @8
        product = 1  # @10
        while n > 4:  # @11
            product = product * 3 % mod  # @12
            n -= 3  # @13
        product = product * n % mod  # @15
        return product  # @16
# %%
def solve(data, s):
    a = data.range(data.num(),2,1000)
    return s.cuttingRope(a)
