class Solution:  # @4 封装本题解法。
    def numberOfArithmeticSlices(self, nums: list[int]) -> int:  # @5
        n = len(nums)  # @6
        total = 0  # @7
        i = 1  # @8
        while i < n:  # @9
            start = i  # @10
            diff = nums[i] - nums[i - 1]  # @11
            while i < n and nums[i] - nums[i - 1] == diff:  # @12
                i += 1  # @13
            count = i - start  # @15
            total += count * (count - 1) // 2  # @16
        return total  # @18
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,64)
    for z in a:
        data.range(z,-1000,1000)
    return s.numberOfArithmeticSlices(a)
