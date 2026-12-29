class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def minInsertions(self, text: str) -> int:  # @5
        n = len(text)  # @6
        if n == 0:  # @7
            return 0  # @8
        dp = [0] * n  # @10
        for i in range(n - 2, -1, -1):  # @11
            inner = 0  # @12
            for j in range(i + 1, n):  # @13
                old = dp[j]  # @14
                if text[i] == text[j]:  # @15
                    dp[j] = inner  # @16
                else:  # @17
                    dp[j] = 1 + min(dp[j], dp[j - 1])  # @18
                inner = old  # @20
        return dp[n - 1]  # @23
# %%
def solve(data, s):
    text = data.line()
    data.check(0 <= len(text) and len(text) <= 32, "text 长度应在 0 到 32 之间。")
    for symbol in text:
        data.check(symbol in "abcdefghijklmnopqrstuvwxyz", "请对照题目限定的字符范围输入。")
    return s.minInsertions(text)
