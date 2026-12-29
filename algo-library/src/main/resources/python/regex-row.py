class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def isMatch(self, text: str, pattern: str) -> bool:  # @5
        n = len(pattern)  # @6
        dp = [False] * (n + 1)  # @7
        dp[0] = True  # @8
        for j in range(2, n + 1):  # @9
            if pattern[j - 1] == '*':  # @10
                dp[j] = dp[j - 2]  # @11
        for ch in text:  # @14
            diagonal = dp[0]  # @15
            dp[0] = False  # @16
            for j in range(1, n + 1):  # @17
                old = dp[j]  # @18
                token = pattern[j - 1]  # @19
                if token == '*':  # @20
                    unit = pattern[j - 2]  # @21
                    matchOne = unit == '.' or unit == ch  # @22
                    dp[j] = dp[j - 2] or matchOne and old  # @23
                else:  # @24
                    dp[j] = diagonal and (token == '.' or token == ch)  # @25
                diagonal = old  # @27
        return dp[n]  # @30
# %%
def solve(data, s):
    text = data.line()
    pattern = data.line()
    data.check(0 <= len(text) and len(text) <= 18, "text 长度应在 0 到 18 之间。")
    for symbol in text:
        data.check(symbol in "abcdefghijklmnopqrstuvwxyz", "请对照题目限定的字符范围输入。")
    data.check(0 <= len(pattern) and len(pattern) <= 20, "pattern 长度应在 0 到 20 之间。")
    for symbol in pattern:
        data.check(symbol in "abcdefghijklmnopqrstuvwxyz.*", "请对照题目限定的字符范围输入。")
    for p in range(len(pattern)):
        data.check(pattern[p] != '*' or p > 0 and pattern[p - 1] != '*', "星号必须紧跟一个字母或点号。")
    return s.isMatch(text, pattern)
