class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def findRepeatNumber(self, nums: list[int]) -> int:  # @5
        n = len(nums)  # @6
        result = -1  # @7
        for i in range(n):  # @8
            x = nums[i] % n  # @9
            if nums[x] >= n:  # @10
                result = x  # @11
                break  # @12
            nums[x] += n  # @14
        for i in range(n):  # @16
            nums[i] %= n  # @17
        return result  # @19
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
