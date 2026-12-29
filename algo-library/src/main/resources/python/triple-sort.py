class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def maximumProduct(self, nums: list[int]) -> int:  # @5
        nums.sort()  # @6
        n = len(nums)  # @7
        big = nums[n - 1] * nums[n - 2] * nums[n - 3]  # @8
        mixed = nums[0] * nums[1] * nums[n - 1]  # @9
        return max(big, mixed)  # @10
# %%
def solve(data, s):
    nums = data.ints()
    data.check(3 <= len(nums) and len(nums) <= 64, "nums 长度应在 3 到 64 之间。")
    for item in nums:
        data.check(-1000 <= item and item <= 1000, "nums 每个值应在 -1000 至 1000 之间。")
    return s.maximumProduct(nums)
