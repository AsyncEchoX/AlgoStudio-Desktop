class Solution:  # @4 封装解法，每次处理一组独立输入。
    def firstBadVersion(self, n: int, bad: int) -> int:  # @5
        lo = 1  # @6
        hi = n  # @7
        while lo < hi:  # @8
            mid = lo + (hi - lo) // 2  # @9
            failed = mid >= bad  # @10
            if failed:  # @11
                hi = mid  # @12
            else:  # @14
                lo = mid + 1  # @15
        return lo  # @18
# %%
def solve(data, s):
    n=data.range(data.num(),1,2147483647)
    bad=data.range(data.num(),1,n)
    return s.firstBadVersion(n,bad)
