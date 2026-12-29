class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def twoSum(self, nums: list[int], target: int) -> list[int]:  # @5
        for i in range(len(nums) - 1):  # @6
            need = target - nums[i]  # @7
            left = i + 1  # @8
            right = len(nums)  # @9
            while left < right:  # @10
                mid = (left + right) // 2  # @11
                if nums[mid] == need:  # @12
                    return [i + 1, mid + 1]  # @13
                if nums[mid] < need:  # @15
                    left = mid + 1  # @16
                else:  # @17
                    right = mid  # @18
        return []  # @22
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
    data.check(found == 1, "需要恰好一对满足目标和的下标。")
    return s.twoSum(nums, target)
