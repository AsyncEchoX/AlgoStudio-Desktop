class Solution:  # @4 封装本题解法。
    def pivotIndex(self, nums: list[int]) -> int:  # @5
        n = len(nums)  # @6
        diff = 0  # @7
        for i in range(0, n - 1):  # @8
            diff += nums[i]  # @9
        ans = -1  # @11
        for i in range(n - 1, 0 - 1, -1):  # @12
            if diff == 0:  # @13
                ans = i  # @14
            if i > 0:  # @16
                diff -= nums[i] + nums[i - 1]  # @17
        return ans  # @20
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,60)
    for z in a:
        data.range(z,-10000,10000)
    return s.pivotIndex(a)
