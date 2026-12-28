class Solution:  # @4 把解法和辅助方法放在同一类中。
    def mySqrt(self, x: int) -> int:  # @5
        lo, hi = 0, min(x, 46340)  # @6
        while lo < hi:  # @7
            mid = lo + (hi - lo + 1) // 2  # @8
            square = mid * mid  # @9 比较中点平方与 x，决定保留哪半段。
            if square <= x:  # @10
                lo = mid  # @11
            else:  # @12
                hi = mid - 1  # @13
        return lo  # @16
# %%
def solve(data, s):
    return s.mySqrt(data.range(data.num(), 0, (2**31 - 1)))
