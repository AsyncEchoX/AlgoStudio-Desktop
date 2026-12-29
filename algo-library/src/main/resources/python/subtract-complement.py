class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def subtractStrings(self, a: str, b: str) -> str:  # @5
        i = 0  # @6
        while i + 1 < len(a) and a[i] == '0':  # @7
            i += 1  # @8
        a = a[i:]  # @10
        j = 0  # @11
        while j + 1 < len(b) and b[j] == '0':  # @12
            j += 1  # @13
        b = b[j:]  # @15
        if a == b:  # @16
            return "0"  # @17
        negative = len(a) < len(b) or len(a) == len(b) and a < b  # @19
        if negative:  # @20
            temp = a  # @21
            a = b  # @22
            b = temp  # @23
        sign = "-" if negative else ""  # @25
        padded = '0' * (len(a) - len(b)) + b  # @26
        digits = ['\0'] * (len(a))  # @27
        carry = 1  # @28
        for pos in range(len(a) - 1, -1, -1):  # @29
            value = int(a[pos]) + 9 - int(padded[pos]) + carry  # @30
            digits[pos] = chr(48 + value % 10)  # @31
            carry = value // 10  # @32
        text = ''.join(digits)  # @34
        start = 0  # @35
        while start + 1 < len(text) and text[start] == '0':  # @36
            start += 1  # @37
        return sign + text[start:]  # @39
# %%
def solve(data, s):
    a = data.line()
    b = data.line()
    data.check(1 <= len(a) and len(a) <= 96, "a 长度应在 1 到 96 之间。")
    for symbol in a:
        data.check(symbol in "0123456789", "请对照题目限定的字符范围输入。")
    data.check(1 <= len(b) and len(b) <= 96, "b 长度应在 1 到 96 之间。")
    for symbol in b:
        data.check(symbol in "0123456789", "请对照题目限定的字符范围输入。")
    return s.subtractStrings(a, b)
