class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def findUnsortedSubarray(self, nums: list[int]) -> int:  # @5
        if len(nums) < 2:  # @6
            return 0  # @7
        high = nums[0]  # @9
        right = -1  # @10
        for i in range(1, len(nums)):  # @11
            if nums[i] < high:  # @12
                right = i  # @13
            high = max(high, nums[i])  # @15
        if right < 0:  # @17
            return 0  # @18
        low = nums[len(nums) - 1]  # @20
        left = right  # @21
        for i in range(len(nums) - 2, -1, -1):  # @22
            if nums[i] > low:  # @23
                left = i  # @24
            low = min(low, nums[i])  # @26
        return right - left + 1  # @28
# %%
def solve(data, s):
    nums = data.ints()
    data.check(0 <= len(nums) and len(nums) <= 64, "nums 长度应在 0 到 64 之间。")
    for item in nums:
        data.check(-2147483648 <= item and item <= 2147483647, "nums 每个值应在 -2147483648 至 2147483647 之间。")
    return s.findUnsortedSubarray(nums)
