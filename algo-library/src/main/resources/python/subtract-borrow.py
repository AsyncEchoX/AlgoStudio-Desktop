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
        out = []  # @26
        borrow = 0  # @27
        i = len(a) - 1  # @28
        j = len(b) - 1  # @29
        while i >= 0:  # @30
            value = int(a[i]) - borrow  # @31
            if j >= 0:  # @32
                value -= int(b[j])  # @33
            borrow = 0  # @35
            if value < 0:  # @36
                value += 10  # @37
                borrow = 1  # @38
            out.append(chr(48 + value))  # @40
            i -= 1  # @41
            j -= 1  # @42
        while len(out) > 1 and out[len(out) - 1] == '0':  # @44
            out.pop()  # @45
        digits = ''.join(out)  # @47
        return sign + digits[::-1]  # @48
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
