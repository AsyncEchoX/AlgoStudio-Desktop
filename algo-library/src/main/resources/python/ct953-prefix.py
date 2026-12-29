class Solution:  # @4 封装本题解法。
    def maxSumAfterPartitioning(self, arr: list[int], k: int) -> int:  # @5
        n = len(arr)  # @6
        dp = [0] * (n + 1)  # @7
        for end in range(1, n + 1):  # @8
            limit = min(end, k)  # @9
            peak = 0  # @10
            for width in range(1, limit + 1):  # @11
                start = end - width  # @12
                peak = max(peak, arr[start])  # @13
                dp[end] = max(dp[end], dp[start] + width * peak)  # @14
        return dp[n]  # @17
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,12)
    for z in a:
        data.range(z,0,100000000)
    b = data.range(data.num(),1,12)
    data.range(b,1,len(a))
    return s.maxSumAfterPartitioning(a, b)
