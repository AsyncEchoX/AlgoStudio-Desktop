class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def find132pattern(self, nums: list[int]) -> bool:  # @5
        if len(nums) < 3:  # @6
            return False  # @7
        low = nums[0]  # @9
        for j in range(1, len(nums) - 1):  # @10
            for k in range(j + 1, len(nums)):  # @11
                if low < nums[k] and nums[k] < nums[j]:  # @12
                    return True  # @13
            low = min(low, nums[j])  # @16
        return False  # @18
# %%
def solve(data, s):
    nums = data.ints()
    data.check(0 <= len(nums) and len(nums) <= 48, "nums 长度应在 0 到 48 之间。")
    for item in nums:
        data.check(-2147483648 <= item and item <= 2147483647, "nums 每个值应在 -2147483648 至 2147483647 之间。")
    return s.find132pattern(nums)
