class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def smallSum(self, nums: list[int]) -> int:  # @5
        total = 0  # @6
        for right in range(len(nums)):  # @7
            for left in range(right):  # @8
                if nums[left] < nums[right]:  # @9
                    total += nums[left]  # @10
        return total  # @14
# %%
def solve(data, s):
    nums = data.ints()
    data.check(0 <= len(nums) and len(nums) <= 36, "nums 长度应在 0 到 36 之间。")
    for item in nums:
        data.check(-2000000000 <= item and item <= 2000000000, "nums 每个值应在 -2000000000 至 2000000000 之间。")
    return s.smallSum(nums)
