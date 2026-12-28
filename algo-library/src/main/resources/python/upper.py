class Solution:  # @4 把解法和辅助方法放在同一类中。
    def upperBound(self, nums: list[int], target: int) -> int:  # @5
        left, right = 0, len(nums)  # @6
        while left < right:  # @7
            mid = left + (right - left) // 2  # @8
            if nums[mid] <= target:  # @9
                left = mid + 1  # @10
            else:  # @11
                right = mid  # @12
        return left  # @15
# %%
def solve(data, s):
    a = data.ints()
    for i in range(1, len(a)):
        data.check(a[i - 1] <= a[i], '二分查找要求数组按非递减顺序排列。')
    return s.upperBound(a, data.num())
