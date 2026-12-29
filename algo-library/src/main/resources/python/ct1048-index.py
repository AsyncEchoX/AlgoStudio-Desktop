class Solution:  # @4 封装本题解法。
    def longestSubsequence(self, arr: list[int], difference: int) -> int:  # @5
        n = len(arr)  # @6
        dp = [0] * (n)  # @7
        best = 0  # @8
        for i in range(0, n):  # @9
            dp[i] = 1  # @10
            for j in range(0, i):  # @11
                if arr[i] - arr[j] == difference:  # @12
                    dp[i] = max(dp[i], dp[j] + 1)  # @13
            best = max(best, dp[i])  # @16
        return best  # @18
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,100)
    for z in a:
        data.range(z,-10000,10000)
    b = data.range(data.num(),-10000,10000)
    return s.longestSubsequence(a, b)
