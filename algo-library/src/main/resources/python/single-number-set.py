class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def singleNumber(self, nums: list[int]) -> int:  # @5
        odd = set()  # @6
        for num in nums:  # @7
            if num in odd:  # @8
                odd.discard(num)  # @9
            else:  # @10
                odd.add(num)  # @11
        for num in nums:  # @14
            if num in odd:  # @15
                return num  # @16
        return 0  # @19
# %%
def solve(data, s):
    nums = data.ints()
    data.check(len(nums) > 0, "至少输入一个数。")
    return s.singleNumber(nums)
