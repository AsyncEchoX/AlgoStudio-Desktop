class Solution:  # @4 封装本题解法。
    def shortestCommonSupersequence(self, str1: str, str2: str) -> str:  # @5
        m = len(str1)  # @6
        n = len(str2)  # @7
        dp = [[0] * (n + 1) for _ in range(m + 1)]  # @8
        for i in range(m, 0 - 1, -1):  # @9
            for j in range(n, 0 - 1, -1):  # @10
                if i == m or j == n:  # @11
                    dp[i][j] = m - i + n - j  # @12
                else:  # @13
                    if str1[i] == str2[j]:  # @14
                        dp[i][j] = 1 + dp[i + 1][j + 1]  # @15
                    else:  # @16
                        dp[i][j] = 1 + min(dp[i + 1][j], dp[i][j + 1])  # @17
        ans = []  # @22
        i = 0  # @23
        j = 0  # @24
        while i < m and j < n:  # @25
            a = str1[i]  # @26
            b = str2[j]  # @27
            tie = dp[i + 1][j] == dp[i][j + 1]  # @28
            if a == b or dp[i + 1][j] < dp[i][j + 1] or (tie and a < b):  # @29
                ans.append(a)  # @30
                i += 1  # @31
                if a == b:  # @32
                    j += 1  # @33
            else:  # @35
                ans.append(b)  # @36
                j += 1  # @37
        return "".join(ans) + str1[i:] + str2[j:]  # @40
# %%
def solve(data, s):
    a = data.line()
    data.range(len(a),1,12)
    data.check(all('a' <= ch <= 'z' for ch in a),"请检查字符串字符。")
    b = data.line()
    data.range(len(b),1,12)
    data.check(all('a' <= ch <= 'z' for ch in b),"请检查字符串字符。")
    return s.shortestCommonSupersequence(a, b)
