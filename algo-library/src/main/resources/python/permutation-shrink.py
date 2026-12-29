class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def checkInclusion(self, pattern: str, text: str) -> bool:  # @5
        remain = [0] * 26  # @6
        for ch in pattern:  # @7
            remain[ord(ch) - ord('a')] += 1  # @8
        left = 0  # @10
        for right in range(len(text)):  # @11
            current = ord(text[right]) - ord('a')  # @12
            remain[current] -= 1  # @13
            while remain[current] < 0:  # @14
                remain[ord(text[left]) - ord('a')] += 1  # @15
                left += 1  # @16
            if right - left + 1 == len(pattern):  # @18
                return True  # @19
        return False  # @22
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
