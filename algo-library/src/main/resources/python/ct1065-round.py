class Solution:  # @4 封装本题解法。
    def stoneGameVII(self, stones: list[int]) -> int:  # @5
        n = len(stones)  # @6
        dp = [[0] * (n) for _ in range(n)]  # @7
        for i in range(1, n):  # @8
            dp[i - 1][i] = max(stones[i - 1], stones[i])  # @9
        for size in range(3, n + 1):  # @11
            for l in range(0, n - size + 1):  # @12
                r = l + size - 1  # @13
                mid = dp[l + 1][r - 1]  # @14
                left = min(stones[l + 1] + dp[l + 2][r], stones[r] + mid)  # @15
                right = min(stones[l] + mid, stones[r - 1] + dp[l][r - 2])  # @16
                dp[l][r] = max(left, right)  # @17
        return dp[0][n - 1]  # @20
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),2,48)
    for z in a:
        data.range(z,1,1000)
    return s.stoneGameVII(a)
