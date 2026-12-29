class Solution:  # @4 封装本题解法。
    def bulbSwitch(self, n):  # @5
        lo, hi = 0, min(n + 1, 31623)  # @6
        while lo + 1 < hi:  # @7
            mid = (lo + hi) // 2  # @8
            if mid * mid <= n:  # @9
                lo = mid  # @10
            else:  # @11
                hi = mid  # @12
        return lo  # @15
# %%
def solve(data,s):
    return s.bulbSwitch(data.range(data.num(),0,1000000000))
