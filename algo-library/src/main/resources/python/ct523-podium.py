class Solution:  # @4 封装本题解法。
    def thirdMax(self, nums: list[int]) -> int:  # @5
        low = -2147483649  # @6
        first, second, third = low, low, low  # @7
        for i in range(len(nums)):  # @8
            x = nums[i]  # @9
            duplicate = x in (first, second, third)  # @10
            if duplicate:  # @11
                continue  # @12
            if x > first:  # @14
                third = second  # @15
                second = first  # @16
                first = x  # @17
            elif x > second:  # @18
                third = second  # @19
                second = x  # @20
            elif x > third:  # @21
                third = x  # @22
        return first if third == low else third  # @25
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a), 1, 80)
    return s.thirdMax(a)
