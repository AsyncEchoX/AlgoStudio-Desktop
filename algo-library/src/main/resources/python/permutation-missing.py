class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def checkInclusion(self, pattern: str, text: str) -> bool:  # @5
        need = [0] * 26  # @6
        missing = len(pattern)  # @7
        for ch in pattern:  # @8
            need[ord(ch) - ord('a')] += 1  # @9
        for i in range(len(text)):  # @11
            add = ord(text[i]) - ord('a')  # @12
            if need[add] > 0:  # @13
                missing -= 1  # @14
            need[add] -= 1  # @16
            if i >= len(pattern):  # @17
                drop = ord(text[i - len(pattern)]) - ord('a')  # @18
                need[drop] += 1  # @19
                if need[drop] > 0:  # @20
                    missing += 1  # @21
            if missing == 0:  # @24
                return True  # @25
        return False  # @28
# %%
def solve(data, s):
    pattern = data.line()
    text = data.line()
    data.check(1 <= len(pattern) and len(pattern) <= 24, "pattern 长度应在 1 到 24 之间。")
    for symbol in pattern:
        data.check(symbol in "abcdefghijklmnopqrstuvwxyz", "请对照题目限定的字符范围输入。")
    data.check(1 <= len(text) and len(text) <= 64, "text 长度应在 1 到 64 之间。")
    for symbol in text:
        data.check(symbol in "abcdefghijklmnopqrstuvwxyz", "请对照题目限定的字符范围输入。")
    return s.checkInclusion(pattern, text)
