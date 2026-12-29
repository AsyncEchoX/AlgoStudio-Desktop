class Solution:  # @4 封装本题解法。
    def maxDotProduct(self, nums1: list[int], nums2: list[int]) -> int:  # @5
        m = len(nums1)  # @6
        n = len(nums2)  # @7
        dp = [[0] * (n + 1) for _ in range(m + 1)]  # @8
        for i in range(0, m + 1):  # @9
            dp[i][0] = -100000000  # @10
        for j in range(1, n + 1):  # @12
            dp[0][j] = -100000000  # @13
        for i in range(1, m + 1):  # @15
            for j in range(1, n + 1):  # @16
                product = nums1[i - 1] * nums2[j - 1]  # @17
                pair = product + max(0, dp[i - 1][j - 1])  # @18
                dp[i][j] = max(pair, max(dp[i - 1][j], dp[i][j - 1]))  # @19
        return dp[m][n]  # @22
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,40)
    for z in a:
        data.range(z,-1000,1000)
    b = data.ints()
    data.range(len(b),1,40)
    for z in b:
        data.range(z,-1000,1000)
    return s.maxDotProduct(a, b)
