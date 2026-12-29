class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def minCut(self, text: str) -> int:  # @5
        n = len(text)  # @6
        if n == 0:  # @7
            return 0  # @8
        dp = [0] * (n + 1)  # @10
        for end in range(n + 1):  # @11
            dp[end] = end - 1  # @12
        for center in range(n):  # @14
            for gap in range(2):  # @15
                left = center  # @16
                right = center + gap  # @17
                while left >= 0 and right < n and text[left] == text[right]:  # @18
                    dp[right + 1] = min(dp[right + 1], dp[left] + 1)  # @19
                    left -= 1  # @20
                    right += 1  # @21
        return dp[n]  # @25
# %%
def solve(data, s):
    text = data.line()
    data.check(0 <= len(text) and len(text) <= 32, "text 长度应在 0 到 32 之间。")
    for symbol in text:
        data.check(symbol in "abcdefghijklmnopqrstuvwxyz", "请对照题目限定的字符范围输入。")
    return s.minCut(text)
