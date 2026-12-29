class Solution:  # @4 封装本题解法。
    def numSubarrayBoundedMax(self, nums: list[int], left: int, right: int) -> int:  # @5
        n = len(nums)  # @6
        total = 0  # @7
        bad = -1  # @8
        hit = -1  # @9
        for i in range(0, n):  # @10
            if nums[i] > right:  # @11
                bad = i  # @12
            if nums[i] >= left:  # @14
                hit = i  # @15
            total += hit - bad  # @17
        return total  # @19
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
