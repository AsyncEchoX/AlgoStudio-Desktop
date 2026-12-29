class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def threeSumClosest(self, nums: list[int], target: int) -> int:  # @5
        nums.sort()  # @6
        best = nums[0] + nums[1] + nums[2]  # @7
        for i in range(len(nums) - 2):  # @8
            left = i + 1  # @9
            right = len(nums) - 1  # @10
            while left < right:  # @11
                total = nums[i] + nums[left] + nums[right]  # @12
                gap = abs(total - target)  # @13
                if gap < abs(best - target) or gap == abs(best - target) and total < best:  # @14
                    best = total  # @15
                if total == target:  # @17
                    return total  # @18
                if total < target:  # @20
                    left += 1  # @21
                else:  # @22
                    right -= 1  # @23
        return best  # @27
# %%
def solve(data, s):
    nums = data.ints()
    target = data.num()
    data.check(3 <= len(nums) and len(nums) <= 18, "nums 长度应在 3 到 18 之间。")
    for item in nums:
        data.check(-10000 <= item and item <= 10000, "nums 每个值应在 -10000 至 10000 之间。")
    data.check(-100000 <= target and target <= 100000, "target 取值为 -100000 至 100000。")
    return s.threeSumClosest(nums, target)
