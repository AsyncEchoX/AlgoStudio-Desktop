class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def singleNumber(self, nums: list[int]) -> list[int]:  # @5
        diff = 0  # @6
        for x in nums:  # @7
            diff ^= x  # @8
        mask = diff & -diff  # @10
        a = 0  # @11
        b = 0  # @12
        for x in nums:  # @13
            if (x & mask) == 0:  # @14
                a ^= x  # @15
            else:  # @16
                b ^= x  # @17
        return [a, b]  # @20
# %%
def solve(data, s):
    nums = data.ints()
    data.check(2 <= len(nums) and len(nums) <= 64, "需要 2 至 64 个整数。")
    freqIn = {}
    singles = 0
    for xIn in nums:
        freqIn[xIn] = freqIn.get(xIn, 0) + 1
    for xIn in nums:
        data.check(freqIn[xIn] <= 2, "每项最多出现两次。")
        if freqIn[xIn] == 1:
            singles += 1
    data.check(singles == 2, "必须恰好有两个值各出现一次。")
    return sorted(s.singleNumber(nums))
