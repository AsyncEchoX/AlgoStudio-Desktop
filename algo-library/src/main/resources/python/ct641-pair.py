class Solution:  # @4 封装本题解法。
    def numberOfArithmeticSlices(self, nums: list[int]) -> int:  # @5
        n = len(nums)  # @6
        total = 0  # @7
        dp = [[0] * (n) for _ in range(n)]  # @8
        for i in range(1, n):  # @9
            for j in range(0, i):  # @10
                diff = nums[i] - nums[j]  # @11
                dp[j][i] = 1  # @12
                for k in range(0, j):  # @13
                    prev = nums[j] - nums[k]  # @14
                    if prev == diff:  # @15
                        dp[j][i] += dp[k][j]  # @16
                total += dp[j][i] - 1  # @19
        return total  # @22
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,32)
    return s.numberOfArithmeticSlices(a)
