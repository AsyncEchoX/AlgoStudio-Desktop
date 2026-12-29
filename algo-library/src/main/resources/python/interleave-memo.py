class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def isInterleave(self, a: str, b: str, target: str) -> bool:  # @5
        if len(a) + len(b) != len(target):  # @6
            return False  # @7
        failed = [[False] * (len(b) + 1) for _ in range(len(a) + 1)]  # @9
        ok = self.walk(a, b, target, 0, 0, failed)  # @10
        return ok  # @11

    def walk(self, a: str, b: str, target: str, i: int, j: int, failed: list[list[bool]]) -> bool:  # @14
        if i + j == len(target):  # @15
            return True  # @16
        if failed[i][j]:  # @18
            return False  # @19
        ch = target[i + j]  # @21
        if i < len(a) and a[i] == ch:  # @22
            ok = self.walk(a, b, target, i + 1, j, failed)  # @23
            if ok:  # @24
                return True  # @25
        if j < len(b) and b[j] == ch:  # @28
            ok = self.walk(a, b, target, i, j + 1, failed)  # @29
            if ok:  # @30
                return True  # @31
        failed[i][j] = True  # @34
        return False  # @35
# %%
def solve(data, s):
    a = data.line()
    b = data.line()
    target = data.line()
    data.check(0 <= len(a) and len(a) <= 20, "a 长度应在 0 到 20 之间。")
    for symbol in a:
        data.check(32 <= ord(symbol) and ord(symbol) <= 126, "请对照题目限定的字符范围输入。")
    data.check(0 <= len(b) and len(b) <= 20, "b 长度应在 0 到 20 之间。")
    for symbol in b:
        data.check(32 <= ord(symbol) and ord(symbol) <= 126, "请对照题目限定的字符范围输入。")
    data.check(0 <= len(target) and len(target) <= 40, "target 长度应在 0 到 40 之间。")
    for symbol in target:
        data.check(32 <= ord(symbol) and ord(symbol) <= 126, "请对照题目限定的字符范围输入。")
    return s.isInterleave(a, b, target)
