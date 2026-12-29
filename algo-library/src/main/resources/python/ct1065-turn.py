class Solution:  # @4 封装本题解法。
    def stoneGameVII(self, stones: list[int]) -> int:  # @5
        n = len(stones)  # @6
        dp = [[0] * (n) for _ in range(n)]  # @7
        sum = [0] * (n + 1)  # @8
        for i in range(0, n):  # @9
            sum[i + 1] = sum[i] + stones[i]  # @10
        for size in range(2, n + 1):  # @12
            for l in range(0, n - size + 1):  # @13
                r = l + size - 1  # @14
                left = sum[r + 1] - sum[l + 1] - dp[l + 1][r]  # @15
                right = sum[r] - sum[l] - dp[l][r - 1]  # @16
                dp[l][r] = max(left, right)  # @17
        return dp[0][n - 1]  # @20
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),2,48)
    for z in a:
        data.range(z,1,1000)
    return s.stoneGameVII(a)
