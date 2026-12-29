class Solution:  # @4 封装本题解法。
    def missingTwo(self, nums: list[int]) -> list[int]:  # @5
        n = len(nums) + 2  # @6
        sum = n * (n + 1) // 2  # @7
        for v in nums:  # @8
            sum -= v  # @9
        mid = sum // 2  # @11
        small = mid * (mid + 1) // 2  # @12
        for v in nums:  # @13
            if v <= mid:  # @14
                small -= v  # @15
        return [small, sum - small]  # @18
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),0,80)
    data.check(len(set(a)) == len(a), "编号不可重复。")
    for v in a:
        data.range(v,1,len(a)+2)
    return s.missingTwo(a)
