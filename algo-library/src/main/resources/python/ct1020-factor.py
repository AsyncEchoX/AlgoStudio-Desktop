class Solution:  # @4 封装本题解法。
    def minSteps(self, n: int) -> int:  # @5
        rest = n  # @6
        total = 0  # @7
        d = 2  # @8
        while d * d <= rest:  # @9
            while rest % d == 0:  # @10
                total += d  # @11
                rest //= d  # @12
            d += 1  # @14
        if rest > 1:  # @16
            total += rest  # @17
        return total  # @19
# %%
def solve(data, s):
    a = data.range(data.num(),1,1000)
    return s.minSteps(a)
