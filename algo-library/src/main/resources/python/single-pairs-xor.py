class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def singleNonDuplicate(self, nums: list[int]) -> int:  # @5
        result = 0  # @6
        for x in nums:  # @7
            result ^= x  # @8
        return result  # @10
# %%
def solve(data, s):
    nums = data.ints()
    for z in range(1, len(nums)):
        data.check(nums[z - 1] <= nums[z], "输入需要非递减。")
    data.check(1 <= len(nums) and len(nums) <= 81, "数组长度在 1 至 81 之间。")
    startIn = 0
    singles = 0
    while startIn < len(nums):
        endIn = startIn + 1
        while endIn < len(nums) and nums[startIn] == nums[endIn]:
            endIn += 1
        data.check(endIn - startIn <= 2, "每个数最多出现两次。")
        if endIn - startIn == 1:
            singles += 1
        startIn = endIn
    data.check(singles == 1, "只能有一个数字出现一次。")
    return s.singleNonDuplicate(nums)
