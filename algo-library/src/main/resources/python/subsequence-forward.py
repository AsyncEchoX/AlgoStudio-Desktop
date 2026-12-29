class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def isSubsequence(self, pattern: str, text: str) -> bool:  # @5
        i = 0  # @6
        j = 0  # @7
        while i < len(pattern) and j < len(text):  # @8
            if pattern[i] == text[j]:  # @9
                i += 1  # @10
            j += 1  # @12
        return i == len(pattern)  # @14
# %%
def solve(data, s):
    pattern = data.line()
    text = data.line()
    data.check(0 <= len(pattern) and len(pattern) <= 48, "pattern 长度应在 0 到 48 之间。")
    for symbol in pattern:
        data.check(symbol in "abcdefghijklmnopqrstuvwxyz", "请对照题目限定的字符范围输入。")
    data.check(0 <= len(text) and len(text) <= 48, "text 长度应在 0 到 48 之间。")
    for symbol in text:
        data.check(symbol in "abcdefghijklmnopqrstuvwxyz", "请对照题目限定的字符范围输入。")
    return s.isSubsequence(pattern, text)
