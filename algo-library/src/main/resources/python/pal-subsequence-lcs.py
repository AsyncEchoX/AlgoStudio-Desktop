class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def longestPalindromeSubseq(self, text: str) -> int:  # @5
        other = text[::-1]  # @6
        n = len(text)  # @7
        dp = [[0] * (n + 1) for _ in range(n + 1)]  # @8
        for i in range(1, n + 1):  # @9
            for j in range(1, n + 1):  # @10
                if text[i - 1] == other[j - 1]:  # @11
                    dp[i][j] = dp[i - 1][j - 1] + 1  # @12
                else:  # @13
                    dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])  # @14
        return dp[n][n]  # @18
# %%
def solve(data, s):
    text = data.line()
    data.check(0 <= len(text) and len(text) <= 28, "text 长度应在 0 到 28 之间。")
    for symbol in text:
        data.check(symbol in "abcdefghijklmnopqrstuvwxyz", "请对照题目限定的字符范围输入。")
    return s.longestPalindromeSubseq(text)
