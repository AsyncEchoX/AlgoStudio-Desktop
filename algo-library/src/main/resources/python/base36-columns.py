class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def add36(self, a: str, b: str) -> str:  # @5
        alphabet = "0123456789abcdefghijklmnopqrstuvwxyz"  # @6
        n = max(len(a), len(b))  # @7
        digits = [0] * (n + 1)  # @8
        for i in range(len(a)):  # @9
            digits[n - i] += alphabet.find(a[len(a) - 1 - i])  # @10
        for j in range(len(b)):  # @12
            digits[n - j] += alphabet.find(b[len(b) - 1 - j])  # @13
        for k in range(n, 0, -1):  # @15
            digits[k - 1] += digits[k] // 36  # @16
            digits[k] %= 36  # @17
        out = []  # @19
        for i in range(n + 1):  # @20
            if digits[i] != 0 or len(out) > 0 or i == n:  # @21
                out.append(alphabet[digits[i]])  # @22
        return ''.join(out)  # @25
# %%
def solve(data, s):
    a = data.line()
    b = data.line()
    data.check(1 <= len(a) and len(a) <= 80, "a 长度应在 1 到 80 之间。")
    for symbol in a:
        data.check(symbol in "0123456789abcdefghijklmnopqrstuvwxyz", "请对照题目限定的字符范围输入。")
    data.check(1 <= len(b) and len(b) <= 80, "b 长度应在 1 到 80 之间。")
    for symbol in b:
        data.check(symbol in "0123456789abcdefghijklmnopqrstuvwxyz", "请对照题目限定的字符范围输入。")
    return s.add36(a, b)
