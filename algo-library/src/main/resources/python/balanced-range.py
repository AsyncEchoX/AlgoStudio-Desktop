class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def findMaxLength(self, nums: list[int]) -> int:  # @5
        best = 0  # @6
        for left in range(len(nums)):  # @7
            balance = 0  # @8
            for right in range(left, len(nums)):  # @9
                balance += 1 if nums[right] == 1 else -1  # @10
                if balance == 0:  # @11
                    best = max(best, right - left + 1)  # @12
        return best  # @16
# %%
def solve(data, s):
    nums = data.ints()
    data.check(0 <= len(nums) and len(nums) <= 64, "nums 长度应在 0 到 64 之间。")
    for item in nums:
        data.check(0 <= item and item <= 1, "nums 每个值应在 0 至 1 之间。")
    return s.findMaxLength(nums)
