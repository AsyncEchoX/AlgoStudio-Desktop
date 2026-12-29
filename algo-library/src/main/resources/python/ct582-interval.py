class Solution:  # @4 封装本题解法。
    def mergeStones(self, stones: list[int], k: int) -> int:  # @5
        n = len(stones)  # @6
        if (n - 1) % (k - 1) != 0:  # @7
            return -1  # @8
        prefix = [0] * (n + 1)  # @10
        for i in range(n):  # @11
            prefix[i + 1] = prefix[i] + stones[i]  # @12
        dp = [[0] * n for _ in range(n)]  # @14
        for width in range(2, n + 1):  # @15
            for l in range(n - width + 1):  # @16
                r = l + width - 1  # @17
                dp[l][r] = 1000000  # @18
                for mid in range(l, r, k - 1):  # @19
                    cost = dp[l][mid] + dp[mid + 1][r]  # @20
                    dp[l][r] = min(dp[l][r], cost)  # @21
                if (width - 1) % (k - 1) == 0:  # @23
                    dp[l][r] += prefix[r + 1] - prefix[l]  # @24
        return dp[0][n - 1]  # @28
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,9)
    for x in a:
        data.range(x,1,100)
    return s.mergeStones(a,data.range(data.num(),2,9))
