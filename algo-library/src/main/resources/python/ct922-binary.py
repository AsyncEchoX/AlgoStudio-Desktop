class Solution:  # @4 封装解法，每次处理一组独立输入。
    def fixedPoint(self, nums: list[int]) -> int:  # @5
        n = len(nums)  # @6
        lo = 0  # @7
        hi = n  # @8
        while lo < hi:  # @9
            mid = lo + (hi - lo) // 2  # @10
            if nums[mid] < mid:  # @11
                lo = mid + 1  # @12
            else:  # @14
                hi = mid  # @15
        if lo < n and nums[lo] == lo:  # @18
            return lo  # @19
        return -1  # @21
# %%
def solve(data, s):
    a=data.ints()
    data.check(len(a)>=1 and len(a)<=48,"数据尺寸无效。")
    for x in a: data.range(x,-2147483648,2147483647)
    data.check(all(x<y for x,y in zip(a,a[1:])),"需要严格递增。")
    return s.fixedPoint(a)
