class Solution:  # @4 封装本题解法。
    def pivotIndex(self, nums: list[int]) -> int:  # @5
        n = len(nums)  # @6
        sum = 0  # @7
        for x in nums:  # @8
            sum += x  # @9
        left = 0  # @11
        for i in range(0, n):  # @12
            right = sum - left - nums[i]  # @13
            if left == right:  # @14
                return i  # @15
            left += nums[i]  # @17
        return -1  # @19
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,60)
    for z in a:
        data.range(z,-10000,10000)
    return s.pivotIndex(a)
