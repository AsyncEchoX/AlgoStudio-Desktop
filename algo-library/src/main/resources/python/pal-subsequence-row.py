class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def longestPalindromeSubseq(self, text: str) -> int:  # @5
        n = len(text)  # @6
        if n == 0:  # @7
            return 0  # @8
        dp = [0] * n  # @10
        for i in range(n - 1, -1, -1):  # @11
            dp[i] = 1  # @12
            inner = 0  # @13
            for j in range(i + 1, n):  # @14
                old = dp[j]  # @15
                if text[i] == text[j]:  # @16
                    dp[j] = inner + 2  # @17
                else:  # @18
                    dp[j] = max(dp[j], dp[j - 1])  # @19
                inner = old  # @21
        return dp[n - 1]  # @24
# %%
def solve(data, s):
    text = data.line()
    data.check(0 <= len(text) and len(text) <= 28, "text 长度应在 0 到 28 之间。")
    for symbol in text:
        data.check(symbol in "abcdefghijklmnopqrstuvwxyz", "请对照题目限定的字符范围输入。")
    return s.longestPalindromeSubseq(text)
