class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def increasingTriplet(self, nums: list[int]) -> bool:  # @5
        n = len(nums)  # @6
        if n < 3:  # @7
            return False  # @8
        high = [0] * n  # @10
        high[n - 1] = nums[n - 1]  # @11
        for i in range(n - 2, -1, -1):  # @12
            high[i] = max(nums[i], high[i + 1])  # @13
        low = nums[0]  # @15
        for i in range(1, n - 1):  # @16
            if low < nums[i] and nums[i] < high[i + 1]:  # @17
                return True  # @18
            low = min(low, nums[i])  # @20
        return False  # @22
# %%
def solve(data, s):
    nums = data.ints()
    data.check(0 <= len(nums) and len(nums) <= 64, "nums 长度应在 0 到 64 之间。")
    for item in nums:
        data.check(-2147483648 <= item and item <= 2147483647, "nums 每个值应在 -2147483648 至 2147483647 之间。")
    return s.increasingTriplet(nums)
