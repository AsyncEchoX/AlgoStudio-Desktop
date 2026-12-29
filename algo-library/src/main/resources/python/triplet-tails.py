class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def increasingTriplet(self, nums: list[int]) -> bool:  # @5
        first = 2147483647  # @6
        second = 2147483647  # @7
        for x in nums:  # @8
            if x <= first:  # @9
                first = x  # @10
            else:  # @11
                if x <= second:  # @12
                    second = x  # @13
                else:  # @14
                    return True  # @15
        return False  # @19
# %%
def solve(data, s):
    nums = data.ints()
    data.check(0 <= len(nums) and len(nums) <= 64, "nums 长度应在 0 到 64 之间。")
    for item in nums:
        data.check(-2147483648 <= item and item <= 2147483647, "nums 每个值应在 -2147483648 至 2147483647 之间。")
    return s.increasingTriplet(nums)
