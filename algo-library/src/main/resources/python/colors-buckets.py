class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def sortColors(self, nums: list[int]) -> list[int]:  # @5
        counts = [0] * 3  # @6
        for color in nums:  # @7
            counts[color] += 1  # @8
        pos = 0  # @10
        for color in range(3):  # @11
            for j in range(counts[color]):  # @12
                nums[pos] = color  # @13
                pos += 1  # @14
        return nums  # @17
# %%
def solve(data, s):
    nums = data.ints()
    data.check(0 <= len(nums) and len(nums) <= 128, "nums 长度应在 0 到 128 之间。")
    for item in nums:
        data.check(0 <= item and item <= 2, "nums 每个值应在 0 至 2 之间。")
    return s.sortColors(nums)
