class Solution:  # @4 封装本题解法。
    def kthFactor(self, n: int, k: int) -> int:  # @5
        d = 1  # @6
        while d * d <= n:  # @7
            if n % d == 0:  # @8
                k -= 1  # @9
                if k == 0:  # @10
                    return d  # @11
            d += 1  # @14
        d -= 1  # @16
        while d >= 1:  # @17
            if n % d == 0 and d * d != n:  # @18
                other = n // d  # @19
                k -= 1  # @20
                if k == 0:  # @21
                    return other  # @22
            d -= 1  # @25
        return -1  # @27
# %%
def solve(data, s):
    a = data.range(data.num(),1,1000)
    b = data.range(data.num(),1,1000)
    return s.kthFactor(a, b)
