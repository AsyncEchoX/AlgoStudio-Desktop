class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def maxMinProduct(self, nums: list[int]) -> int:  # @5
        best = 0  # @6
        for left in range(len(nums)):  # @7
            total = 0  # @8
            minimum = nums[left]  # @9
            for right in range(left, len(nums)):  # @10
                total += nums[right]  # @11
                minimum = min(minimum, nums[right])  # @12
                best = max(best, total * minimum)  # @13
        return best  # @16
# %%
def solve(data, s):
    nums = data.ints()
    data.check(1 <= len(nums) and len(nums) <= 48, "nums 长度应在 1 到 48 之间。")
    for item in nums:
        data.check(0 <= item and item <= 100000000, "nums 每个值应在 0 至 100000000 之间。")
    return s.maxMinProduct(nums)
