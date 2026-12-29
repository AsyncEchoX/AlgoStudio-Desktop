class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def addBinary(self, a: str, b: str) -> str:  # @5
        i = len(a) - 1  # @6
        j = len(b) - 1  # @7
        carry = 0  # @8
        out = []  # @9
        while i >= 0 or j >= 0 or carry != 0:  # @10
            total = carry  # @11
            if i >= 0:  # @12
                total += ord(a[i]) - ord('0')  # @13
                i -= 1  # @14
            if j >= 0:  # @16
                total += ord(b[j]) - ord('0')  # @17
                j -= 1  # @18
            out.append(chr(ord('0') + total % 2))  # @20
            carry = total // 2  # @21
        return ''.join(out)[::-1]  # @23
# %%
def solve(data, s):
    a = data.line()
    b = data.line()
    data.check(1 <= len(a) and len(a) <= 64, "a 长度应在 1 到 64 之间。")
    for symbol in a:
        data.check(symbol in "01", "请对照题目限定的字符范围输入。")
    data.check(len(a) == 1 or a[0] != '0', "请去掉前导零。")
    data.check(1 <= len(b) and len(b) <= 64, "b 长度应在 1 到 64 之间。")
    for symbol in b:
        data.check(symbol in "01", "请对照题目限定的字符范围输入。")
    data.check(len(b) == 1 or b[0] != '0', "请去掉前导零。")
    return s.addBinary(a, b)
