class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def isAnagram(self, a: str, b: str) -> bool:  # @5
        if len(a) != len(b):  # @6
            return False  # @7
        counts = [0] * 26  # @9
        for ch in a:  # @10
            counts[ord(ch) - ord('a')] += 1  # @11
        for ch in b:  # @13
            pos = ord(ch) - ord('a')  # @14
            if counts[pos] == 0:  # @15
                return False  # @16
            counts[pos] -= 1  # @18
        return True  # @20
# %%
def solve(data, s):
    a = data.line()
    b = data.line()
    data.check(0 <= len(a) and len(a) <= 64, "a 长度应在 0 到 64 之间。")
    for symbol in a:
        data.check(symbol in "abcdefghijklmnopqrstuvwxyz", "请对照题目限定的字符范围输入。")
    data.check(0 <= len(b) and len(b) <= 64, "b 长度应在 0 到 64 之间。")
    for symbol in b:
        data.check(symbol in "abcdefghijklmnopqrstuvwxyz", "请对照题目限定的字符范围输入。")
    return s.isAnagram(a, b)
