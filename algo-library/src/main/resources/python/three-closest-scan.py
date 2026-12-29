class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def threeSumClosest(self, nums: list[int], target: int) -> int:  # @5
        best = nums[0] + nums[1] + nums[2]  # @6
        for i in range(len(nums) - 2):  # @7
            for j in range(i + 1, len(nums) - 1):  # @8
                for k in range(j + 1, len(nums)):  # @9
                    total = nums[i] + nums[j] + nums[k]  # @10
                    diff = abs(total - target)  # @11
                    if diff < abs(best - target) or diff == abs(best - target) and total < best:  # @12
                        best = total  # @13
        return best  # @18
# %%
def solve(data, s):
    nums = data.ints()
    target = data.num()
    data.check(3 <= len(nums) and len(nums) <= 18, "nums 长度应在 3 到 18 之间。")
    for item in nums:
        data.check(-10000 <= item and item <= 10000, "nums 每个值应在 -10000 至 10000 之间。")
    data.check(-100000 <= target and target <= 100000, "target 取值为 -100000 至 100000。")
    return s.threeSumClosest(nums, target)
