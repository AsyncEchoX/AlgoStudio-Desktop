class Solution:  # @4 封装本题解法。
    def subtract36(self,a,b):  # @5
        alphabet = "0123456789abcdefghijklmnopqrstuvwxyz"  # @6
        i = j = 0  # @7
        while i+1 < len(a) and a[i] == '0':  # @8
            i += 1  # @9
        while j+1 < len(b) and b[j] == '0':  # @11
            j += 1  # @12
        a = a[i:]  # @14
        b = b[j:]  # @15
        neg = len(a)<len(b) or len(a)==len(b) and a<b  # @16
        if neg:  # @17
            temp = a  # @18
            a = b  # @19
            b = temp  # @20
        n = len(a)  # @22
        b = b.zfill(n)  # @23
        out = ['0']*n  # @24
        carry = 1  # @25
        for pos in range(n-1,-1,-1):  # @26
            x = alphabet.index(a[pos])  # @27
            y = alphabet.index(b[pos])  # @28
            value = x + (35-y) + carry  # @29
            out[pos] = alphabet[value%36]  # @30
            carry = value//36  # @31
        first = 0  # @33
        while first+1 < n and out[first] == '0':  # @34
            first += 1  # @35
        result = ("-" if neg else "") + "".join(out[first:])  # @37
        return result  # @38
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
    return s.subtract36(a, b)
