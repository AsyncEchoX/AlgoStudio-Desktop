class Solution:  # @4 封装本题解法。
    def numSubarrayBoundedMax(self, nums: list[int], left: int, right: int) -> int:  # @5
        n = len(nums)  # @6
        total = 0  # @7
        upper = 0  # @8
        lower = 0  # @9
        for i in range(0, n):  # @10
            if nums[i] <= right:  # @11
                upper += 1  # @12
            else:  # @13
                upper = 0  # @14
            if nums[i] < left:  # @16
                lower += 1  # @17
            else:  # @18
                lower = 0  # @19
            total += upper - lower  # @21
        return total  # @23
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,64)
    for z in a:
        data.range(z,0,1000000000)
    b = data.range(data.num(),0,1000000000)
    c = data.range(data.num(),0,1000000000)
    data.check(b<=c,"下界不能超过上界。")
    return s.numSubarrayBoundedMax(a, b, c)
