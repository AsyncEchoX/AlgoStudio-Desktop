class Solution:  # @4 封装本题解法。
    def cuttingRope(self, n: int) -> int:  # @5
        mod = 1000000007  # @6
        if n <= 3:  # @7
            return n - 1  # @8
        exp = n // 3  # @10
        ans = 1  # @11
        if n % 3 == 1:  # @12
            exp -= 1  # @13
            ans = 4  # @14
        else:  # @15
            if n % 3 == 2:  # @16
                ans = 2  # @17
        base = 3  # @20
        while exp > 0:  # @21
            if exp % 2 == 1:  # @22
                ans = ans * base % mod  # @23
            base = base * base % mod  # @25
            exp //= 2  # @26
        return ans  # @28
# %%
def solve(data, s):
    a = data.range(data.num(),2,1000)
    return s.cuttingRope(a)
