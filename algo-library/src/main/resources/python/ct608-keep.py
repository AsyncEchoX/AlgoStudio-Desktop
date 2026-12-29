class Solution:  # @4 封装本题解法。
    def minDistance(self, word1: str, word2: str) -> int:  # @5
        m = len(word1)  # @6
        n = len(word2)  # @7
        dp = [0] * (n + 1)  # @8
        for i in range(1, m + 1):  # @9
            diag = 0  # @10
            for j in range(1, n + 1):  # @11
                above = dp[j]  # @12
                if word1[i - 1] == word2[j - 1]:  # @13
                    dp[j] = diag + 1  # @14
                else:  # @15
                    dp[j] = max(dp[j - 1], above)  # @16
                diag = above  # @18
        return m + n - 2 * dp[n]  # @21
# %%
def solve(data, s):
    a = data.line()
    data.range(len(a),1,24)
    data.check(all('a' <= ch <= 'z' for ch in a),"请检查字符串字符。")
    b = data.line()
    data.range(len(b),1,24)
    data.check(all('a' <= ch <= 'z' for ch in b),"请检查字符串字符。")
    return s.minDistance(a, b)
