class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def maximumProduct(self, nums: list[int]) -> int:  # @5
        first = -1001  # @6
        second = -1001  # @7
        third = -1001  # @8
        low = 1001  # @9
        nextLow = 1001  # @10
        for x in nums:  # @11
            if x > first:  # @12
                third = second  # @13
                second = first  # @14
                first = x  # @15
            else:  # @16
                if x > second:  # @17
                    third = second  # @18
                    second = x  # @19
                else:  # @20
                    third = max(third, x)  # @21
            if x < low:  # @24
                nextLow = low  # @25
                low = x  # @26
            else:  # @27
                nextLow = min(nextLow, x)  # @28
        return max(first * second * third, low * nextLow * first)  # @31
# %%
def solve(data, s):
    nums = data.ints()
    data.check(3 <= len(nums) and len(nums) <= 64, "nums 长度应在 3 到 64 之间。")
    for item in nums:
        data.check(-1000 <= item and item <= 1000, "nums 每个值应在 -1000 至 1000 之间。")
    return s.maximumProduct(nums)
