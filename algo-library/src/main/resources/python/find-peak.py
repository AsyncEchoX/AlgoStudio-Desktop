class Solution:  # @4 把解法和辅助方法放在同一类中。
    def findPeakElement(self, nums: list[int]) -> int:  # @5
        lo, hi = 0, len(nums) - 1  # @6
        while lo < hi:  # @7
            mid = lo + (hi - lo) // 2  # @8
            if nums[mid] < nums[mid + 1]:  # @9
                lo = mid + 1  # @10
            else:  # @11
                hi = mid  # @12
        return lo  # @15
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) > 0, '数组不能为空')
    for i in range(1, len(a)):
        data.check(a[i] != a[i - 1], '相邻高度必须不同')
    return s.findPeakElement(a)
