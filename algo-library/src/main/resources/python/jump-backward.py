class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def canJump(self, nums: list[int]) -> bool:  # @5
        goal = len(nums) - 1  # @6
        for i in range(goal - 1, -1, -1):  # @7
            if nums[i] >= goal - i:  # @8
                goal = i  # @9
        return goal == 0  # @12
# %%
def solve(data, s):
    nums = data.ints()
    data.check(0 <= len(nums) and len(nums) <= 128, "nums 长度应在 0 到 128 之间。")
    for item in nums:
        data.check(0 <= item and item <= 1000000000, "nums 每个值应在 0 至 1000000000 之间。")
    return s.canJump(nums)
