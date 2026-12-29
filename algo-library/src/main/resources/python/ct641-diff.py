class Solution:  # @4 封装本题解法。
    def numberOfArithmeticSlices(self, nums: list[int]) -> int:  # @5
        n = len(nums)  # @6
        total = 0  # @7
        dp = []  # @8
        for i in range(0, n):  # @9
            dp.append({})  # @10
            for j in range(0, i):  # @11
                diff = nums[i] - nums[j]  # @12
                extend = dp[j].get(diff, 0)  # @13
                total += extend  # @14
                old = dp[i].get(diff, 0)  # @15
                dp[i][diff] = old + extend + 1  # @16
        return total  # @19
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,32)
    return s.numberOfArithmeticSlices(a)
