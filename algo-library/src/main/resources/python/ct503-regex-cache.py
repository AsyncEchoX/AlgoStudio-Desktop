class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def isMatch(self, text: str, pattern: str) -> bool:  # @5
        memo = [[0] * (len(pattern) + 1) for _ in range(len(text) + 1)]  # @6
        ok = self.matchFrom(text, pattern, 0, 0, memo)  # @7
        return ok  # @8

    def matchFrom(self, text: str, pattern: str, i: int, j: int, memo: list[list[int]]) -> bool:  # @11
        if j == len(pattern):  # @12
            return i == len(text)  # @13
        if memo[i][j] != 0:  # @15
            return memo[i][j] == 1  # @16
        first = i < len(text) and (pattern[j] == '.' or pattern[j] == text[i])  # @18
        ok = False  # @19
        if j + 1 < len(pattern) and pattern[j + 1] == '*':  # @20
            ok = self.matchFrom(text, pattern, i, j + 2, memo)  # @21
            if not ok and first:  # @22
                ok = self.matchFrom(text, pattern, i + 1, j, memo)  # @23
        else:  # @25
            if first:  # @26
                ok = self.matchFrom(text, pattern, i + 1, j + 1, memo)  # @27
        memo[i][j] = 1 if ok else -1  # @30
        return ok  # @31
# %%
def solve(data, s):
    text = data.line()
    pattern = data.line()
    data.check(0 <= len(text) and len(text) <= 18, "text 长度应在 0 到 18 之间。")
    for symbol in text:
        data.check(symbol in "abcdefghijklmnopqrstuvwxyz", "请对照题目限定的字符范围输入。")
    data.check(0 <= len(pattern) and len(pattern) <= 20, "pattern 长度应在 0 到 20 之间。")
    for symbol in pattern:
        data.check(symbol in "abcdefghijklmnopqrstuvwxyz.*", "请对照题目限定的字符范围输入。")
    for p in range(len(pattern)):
        data.check(pattern[p] != '*' or p > 0 and pattern[p - 1] != '*', "星号必须紧跟一个字母或点号。")
    return s.isMatch(text, pattern)
