class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def longestDupSubstring(self, text: str) -> str:  # @5
        best = 0  # @6
        start = 0  # @7
        for gap in range(1, len(text)):  # @8
            run = 0  # @9
            for i in range(len(text) - gap):  # @10
                if text[i] == text[i + gap]:  # @11
                    run += 1  # @12
                    pos = i - run + 1  # @13
                    if run > best or run == best and pos < start:  # @14
                        start = pos  # @15
                        best = run  # @16
                else:  # @18
                    run = 0  # @19
        return text[start:start + best]  # @23
# %%
def solve(data, s):
    text = data.line()
    data.check(0 <= len(text) and len(text) <= 24, "text 长度应在 0 到 24 之间。")
    for symbol in text:
        data.check(symbol in "abcdefghijklmnopqrstuvwxyz", "请对照题目限定的字符范围输入。")
    return s.longestDupSubstring(text)
