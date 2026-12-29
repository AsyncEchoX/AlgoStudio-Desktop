class Solution:  # @4 封装本题解法。
    def maximizeSweetness(self, sweetness: list[int], k: int) -> int:  # @5
        n = len(sweetness)  # @6
        groups = k + 1  # @7
        prefix = [0] * (n + 1)  # @8
        dp = [[0] * (n + 1) for _ in range(groups + 1)]  # @9
        for i in range(1, n + 1):  # @10
            prefix[i] = prefix[i - 1] + sweetness[i - 1]  # @11
            dp[1][i] = prefix[i]  # @12
        for g in range(2, groups + 1):  # @14
            for i in range(g, n + 1):  # @15
                for j in range(g - 1, i):  # @16
                    last = prefix[i] - prefix[j]  # @17
                    value = min(dp[g - 1][j], last)  # @18
                    dp[g][i] = max(dp[g][i], value)  # @19
        return dp[groups][n]  # @23
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,16)
    for z in a:
        data.range(z,1,100000)
    b = data.range(data.num(),0,15)
    data.range(b,0,len(a)-1)
    return s.maximizeSweetness(a, b)
