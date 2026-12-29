class Solution:  # @4 封装本题解法。
    def twoSum(self,nums,target):  # @5

        n = len(nums)  # @7
        for i in range(n-1):  # @8
            need = target-nums[i]  # @9
            l = i+1  # @10
            r = n  # @11
            while l<r:  # @12
                mid = (l+r)//2  # @13
                if nums[mid]==need:  # @14
                    return [nums[i],nums[mid]]  # @15
                if nums[mid]<need:  # @17
                    l = mid+1  # @18
                else:  # @19
                    r = mid  # @20
        return []  # @24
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
