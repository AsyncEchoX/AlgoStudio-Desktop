class Solution:  # @4 封装本题解法。
    def minimumDeleteSum(self, s1: str, s2: str) -> int:  # @5
        m = len(s1)  # @6
        n = len(s2)  # @7
        sum = 0  # @8
        for i in range(0, m):  # @9
            sum += ord(s1[i])  # @10
        for j in range(0, n):  # @12
            sum += ord(s2[j])  # @13
        dp = [0] * (n + 1)  # @15
        for i in range(1, m + 1):  # @16
            diag = 0  # @17
            for j in range(1, n + 1):  # @18
                old = dp[j]  # @19
                if s1[i - 1] == s2[j - 1]:  # @20
                    dp[j] = diag + ord(s1[i - 1])  # @21
                else:  # @22
                    dp[j] = max(old, dp[j - 1])  # @23
                diag = old  # @25
        return sum - 2 * dp[n]  # @28
# %%
def solve(data, s):
    a = data.line()
    data.range(len(a),1,24)
    data.check(all('a' <= ch <= 'z' for ch in a),"请检查字符串字符。")
    b = data.line()
    data.range(len(b),1,24)
    data.check(all('a' <= ch <= 'z' for ch in b),"请检查字符串字符。")
    return s.minimumDeleteSum(a, b)
