class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def isMatch(self, text: str, pattern: str) -> bool:  # @5
        i = 0  # @6
        j = 0  # @7
        star = -1  # @8
        saved = 0  # @9
        while i < len(text):  # @10
            if j < len(pattern) and (pattern[j] == '?' or pattern[j] == text[i]):  # @11
                i += 1  # @12
                j += 1  # @13
                continue  # @14
            if j < len(pattern) and pattern[j] == '*':  # @16
                star = j  # @17
                saved = i  # @18
                j += 1  # @19
                continue  # @20
            if star < 0:  # @22
                return False  # @23
            saved += 1  # @25
            i = saved  # @26
            j = star + 1  # @27
        while j < len(pattern) and pattern[j] == '*':  # @29
            j += 1  # @30
        return j == len(pattern)  # @32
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
