class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def findRepeatNumber(self, nums: list[int]) -> int:  # @5
        seen = set()  # @6
        for x in nums:  # @7
            if x in seen:  # @8
                return x  # @9
            seen.add(x)  # @11
        return -1  # @13
# %%
def solve(data, s):
    nums = data.ints()
    data.check(2 <= len(nums) and len(nums) <= 64, "nums 长度应在 2 到 64 之间。")
    for item in nums:
        data.check(0 <= item and item <= 63, "nums 每个值应在 0 至 63 之间。")
    distinctIn = set()
    for xIn in nums:
        data.check(xIn < len(nums), "每项应小于数组长度。")
        distinctIn.add(xIn)
    data.check(len(distinctIn) < len(nums), "需要至少一组重复值。")
    return s.findRepeatNumber(nums)
