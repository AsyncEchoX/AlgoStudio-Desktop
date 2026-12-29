class Solution:  # @4 封装本题解法。
    def minDistance(self, word1: str, word2: str) -> int:  # @5
        m = len(word1)  # @6
        n = len(word2)  # @7
        dp = [[0] * (n + 1) for _ in range(m + 1)]  # @8
        for i in range(1, m + 1):  # @9
            dp[i][0] = i  # @10
        for j in range(1, n + 1):  # @12
            dp[0][j] = j  # @13
        for i in range(1, m + 1):  # @15
            for j in range(1, n + 1):  # @16
                if word1[i - 1] == word2[j - 1]:  # @17
                    dp[i][j] = dp[i - 1][j - 1]  # @18
                else:  # @19
                    dp[i][j] = 1 + min(dp[i - 1][j], dp[i][j - 1])  # @20
        return dp[m][n]  # @24
# %%
def solve(data, s):
    a = data.line()
    data.range(len(a),1,24)
    data.check(all('a' <= ch <= 'z' for ch in a),"请检查字符串字符。")
    b = data.line()
    data.range(len(b),1,24)
    data.check(all('a' <= ch <= 'z' for ch in b),"请检查字符串字符。")
    return s.minDistance(a, b)
