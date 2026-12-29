class Solution:  # @4 封装本题解法。
    def missingTwo(self, nums: list[int]) -> list[int]:  # @5
        n = len(nums) + 2  # @6
        both = 0  # @7
        for v in range(1, n + 1):  # @8
            both ^= v  # @9
        for v in nums:  # @11
            both ^= v  # @12
        bit = both & -both  # @14
        x = 0  # @15
        for v in range(1, n + 1):  # @16
            if v & bit:  # @17
                x ^= v  # @18
        for v in nums:  # @21
            if v & bit:  # @22
                x ^= v  # @23
        y = both ^ x  # @26
        return [min(x,y), max(x,y)]  # @27
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),0,80)
    data.check(len(set(a)) == len(a), "编号不可重复。")
    for v in a:
        data.range(v,1,len(a)+2)
    return s.missingTwo(a)
