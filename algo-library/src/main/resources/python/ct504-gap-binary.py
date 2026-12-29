class Solution:  # @4 封装本题解法。
    def missingNumber(self, nums: list[int]) -> int:  # @5
        left = 0  # @6
        right = len(nums)  # @7
        while left < right:  # @8
            mid = left + (right - left) // 2  # @9
            if nums[mid] == mid:  # @10
                left = mid + 1  # @11
            else:  # @12
                right = mid  # @13
        return left  # @16
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) <= 80, "最多输入 80 个数。")
    for i in range(len(a)):
        data.range(a[i], 0, len(a))
        data.check(i == 0 or a[i - 1] < a[i], "编号应严格递增。")
    return s.missingNumber(a)
