class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def add36(self, a: str, b: str) -> str:  # @5
        alphabet = "0123456789abcdefghijklmnopqrstuvwxyz"  # @6
        i = len(a) - 1  # @7
        j = len(b) - 1  # @8
        carry = 0  # @9
        digits = []  # @10
        while i >= 0 or j >= 0 or carry > 0:  # @11
            total = carry  # @12
            if i >= 0:  # @13
                total += alphabet.find(a[i])  # @14
                i -= 1  # @15
            if j >= 0:  # @17
                total += alphabet.find(b[j])  # @18
                j -= 1  # @19
            digits.append(alphabet[total % 36])  # @21
            carry = total // 36  # @22
        while len(digits) > 1 and digits[len(digits) - 1] == '0':  # @24
            digits.pop()  # @25
        backward = ''.join(digits)  # @27
        return backward[::-1]  # @28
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
