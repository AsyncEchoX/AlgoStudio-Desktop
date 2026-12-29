class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def firstUniqChar(self, text: str) -> int:  # @5
        counts = [0] * 26  # @6
        for ch in text:  # @7
            counts[ord(ch) - ord('a')] += 1  # @8
        for i in range(len(text)):  # @10
            if counts[ord(text[i]) - ord('a')] == 1:  # @11
                return i  # @12
        return -1  # @15
# %%
def solve(data, s):
    text = data.line()
    data.check(0 <= len(text) and len(text) <= 64, "text 长度应在 0 到 64 之间。")
    for symbol in text:
        data.check(symbol in "abcdefghijklmnopqrstuvwxyz", "请对照题目限定的字符范围输入。")
    return s.firstUniqChar(text)
