class Solution:  # @4 封装解法，每次处理一组独立输入。
    def isPerfectSquare(self, x: int) -> bool:  # @5
        lo = 1  # @6
        hi = x  # @7
        while lo <= hi:  # @8
            mid = lo + (hi - lo) // 2  # @9
            square = mid * mid  # @10
            if square == x:  # @11
                return True  # @12
            if square < x:  # @14
                lo = mid + 1  # @15
            else:  # @17
                hi = mid - 1  # @18
        return False  # @21
# %%
def solve(data, s):
    x=data.range(data.num(),1,2147483647)
    return s.isPerfectSquare(x)
