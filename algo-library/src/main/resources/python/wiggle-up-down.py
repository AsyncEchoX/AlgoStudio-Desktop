class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def wiggleMaxLength(self, nums: list[int]) -> int:  # @5
        if len(nums) == 0:  # @6
            return 0  # @7
        up = 1  # @9
        down = 1  # @10
        for i in range(1, len(nums)):  # @11
            if nums[i] > nums[i - 1]:  # @12
                up = down + 1  # @13
            if nums[i] < nums[i - 1]:  # @15
                down = up + 1  # @16
        return max(up, down)  # @19
# %%
def solve(data, s):
    nums = data.ints()
    data.check(0 <= len(nums) and len(nums) <= 36, "nums 长度应在 0 到 36 之间。")
    for item in nums:
        data.check(-2147483648 <= item and item <= 2147483647, "nums 每个值应在 -2147483648 至 2147483647 之间。")
    return s.wiggleMaxLength(nums)
