class Solution:  # @4 封装本题解法。
    def minimumDeleteSum(self, s1: str, s2: str) -> int:  # @5
        m = len(s1)  # @6
        n = len(s2)  # @7
        dp = [[0] * (n + 1) for _ in range(m + 1)]  # @8
        for i in range(1, m + 1):  # @9
            dp[i][0] = dp[i - 1][0] + ord(s1[i - 1])  # @10
        for j in range(1, n + 1):  # @12
            dp[0][j] = dp[0][j - 1] + ord(s2[j - 1])  # @13
        for i in range(1, m + 1):  # @15
            for j in range(1, n + 1):  # @16
                if s1[i - 1] == s2[j - 1]:  # @17
                    dp[i][j] = dp[i - 1][j - 1]  # @18
                else:  # @19
                    a = dp[i - 1][j] + ord(s1[i - 1])  # @20
                    b = dp[i][j - 1] + ord(s2[j - 1])  # @21
                    dp[i][j] = min(a, b)  # @22
        return dp[m][n]  # @26
# %%
def solve(data, s):
    a = data.line()
    data.range(len(a),1,24)
    data.check(all('a' <= ch <= 'z' for ch in a),"请检查字符串字符。")
    b = data.line()
    data.range(len(b),1,24)
    data.check(all('a' <= ch <= 'z' for ch in b),"请检查字符串字符。")
    return s.minimumDeleteSum(a, b)
