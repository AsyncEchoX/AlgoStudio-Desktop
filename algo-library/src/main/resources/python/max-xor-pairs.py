class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def findMaximumXOR(self, nums: list[int]) -> int:  # @5
        best = 0  # @6
        for i in range(len(nums)):  # @7
            for j in range(i + 1, len(nums)):  # @8
                value = nums[i] ^ nums[j]  # @9
                best = max(best, value)  # @10
        return best  # @13
# %%
def solve(data, s):
    nums = data.ints()
    data.check(1 <= len(nums) and len(nums) <= 16, "nums 长度应在 1 到 16 之间。")
    for item in nums:
        data.check(0 <= item and item <= 2147483647, "nums 每个值应在 0 至 2147483647 之间。")
    return s.findMaximumXOR(nums)
