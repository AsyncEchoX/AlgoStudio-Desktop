class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def isSubsequence(self, pattern: str, text: str) -> bool:  # @5
        positions = []  # @6
        for code in range(26):  # @7
            positions.append([])  # @8
        for i in range(len(text)):  # @10
            key = ord(text[i]) - ord('a')  # @11
            positions[key].append(i)  # @12
        prev = -1  # @14
        for ch in pattern:  # @15
            key = ord(ch) - ord('a')  # @16
            left = 0  # @17
            right = len(positions[key])  # @18
            while left < right:  # @19
                mid = (left + right) // 2  # @20
                if positions[key][mid] <= prev:  # @21
                    left = mid + 1  # @22
                else:  # @23
                    right = mid  # @24
            if left == len(positions[key]):  # @27
                return False  # @28
            prev = positions[key][left]  # @30
        return True  # @32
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
