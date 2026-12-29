class Solution:  # @4 封装本题解法。
    def numberOfArithmeticSlices(self, nums: list[int]) -> int:  # @5
        n = len(nums)  # @6
        total = 0  # @7
        ending = 0  # @8
        for i in range(2, n):  # @9
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:  # @10
                ending += 1  # @11
            else:  # @12
                ending = 0  # @13
            total += ending  # @15
        return total  # @17
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,64)
    for z in a:
        data.range(z,-1000,1000)
    return s.numberOfArithmeticSlices(a)
