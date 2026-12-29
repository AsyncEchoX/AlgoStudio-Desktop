class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def longestPalindrome(self, text: str) -> int:  # @5
        freq = [0] * 128  # @6
        for ch in text:  # @7
            freq[ord(ch)] += 1  # @8
        length = 0  # @10
        for amount in freq:  # @11
            length += amount // 2 * 2  # @12
        if length < len(text):  # @14
            length += 1  # @15
        return length  # @17
# %%
def solve(data, s):
    text = data.line()
    data.check(0 <= len(text) and len(text) <= 64, "text 长度应在 0 到 64 之间。")
    for symbol in text:
        data.check(symbol in "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ", "请对照题目限定的字符范围输入。")
    return s.longestPalindrome(text)
