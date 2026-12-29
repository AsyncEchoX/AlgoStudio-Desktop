class Solution:  # @4 封装本题解法。
    def twoSum(self,nums,target):  # @5

        l = 0  # @7
        r = len(nums)-1  # @8
        while l<r:  # @9
            total = nums[l]+nums[r]  # @10
            if total==target:  # @11
                return [nums[l],nums[r]]  # @12
            if total<target:  # @14
                l += 1  # @15
            else:  # @16
                r -= 1  # @17
        return []  # @20
# %%
def solve(data, s):
    nums = data.ints()
    target = data.num()
    data.check(2 <= len(nums) and len(nums) <= 64, "nums 长度应在 2 到 64 之间。")
    for item in nums:
        data.check(-1000000000 <= item and item <= 1000000000, "nums 每个值应在 -1000000000 至 1000000000 之间。")
    for z in range(1, len(nums)):
        data.check(nums[z - 1] <= nums[z], "输入需要非递减。")
    data.check(-1000000000 <= target and target <= 1000000000, "target 取值为 -1000000000 至 1000000000。")
    found = 0
    for iIn in range(len(nums)):
        for jIn in range(iIn + 1, len(nums)):
            if nums[iIn] + nums[jIn] == target:
                found += 1
    data.check(found >= 1, "需要至少一对满足目标和的下标。")
    return s.twoSum(nums, target)
