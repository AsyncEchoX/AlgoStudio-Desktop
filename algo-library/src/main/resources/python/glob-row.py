class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def isMatch(self, text: str, pattern: str) -> bool:  # @5
        n = len(pattern)  # @6
        dp = [False] * (n + 1)  # @7
        dp[0] = True  # @8
        for j in range(1, n + 1):  # @9
            dp[j] = dp[j - 1] and pattern[j - 1] == '*'  # @10
        for ch in text:  # @12
            diagonal = dp[0]  # @13
            dp[0] = False  # @14
            for j in range(1, n + 1):  # @15
                old = dp[j]  # @16
                if pattern[j - 1] == '*':  # @17
                    dp[j] = dp[j - 1] or old  # @18
                else:  # @19
                    dp[j] = diagonal and (pattern[j - 1] == '?' or pattern[j - 1] == ch)  # @20
                diagonal = old  # @22
        return dp[n]  # @25
# %%
def solve(data, s):
    text = data.line()
    pattern = data.line()
    data.check(0 <= len(text) and len(text) <= 32, "text 长度应在 0 到 32 之间。")
    for symbol in text:
        data.check(symbol in "abcdefghijklmnopqrstuvwxyz", "请对照题目限定的字符范围输入。")
    data.check(0 <= len(pattern) and len(pattern) <= 24, "pattern 长度应在 0 到 24 之间。")
    for symbol in pattern:
        data.check(symbol in "abcdefghijklmnopqrstuvwxyz?*", "请对照题目限定的字符范围输入。")
    return s.isMatch(text, pattern)
