class Solution:  # @4 封装本题解法。
    def longestSubsequence(self, arr: list[int], difference: int) -> int:  # @5
        n = len(arr)  # @6
        dp = {}  # @7
        best = 0  # @8
        for i in range(0, n):  # @9
            x = arr[i]  # @10
            prev = x - difference  # @11
            size = dp.get(prev, 0) + 1  # @12
            dp[x] = size  # @13
            best = max(best, size)  # @14
        return best  # @16
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,100)
    for z in a:
        data.range(z,-10000,10000)
    b = data.range(data.num(),-10000,10000)
    return s.longestSubsequence(a, b)
