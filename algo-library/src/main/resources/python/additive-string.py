class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def isAdditiveNumber(self, text: str) -> bool:  # @5
        n = len(text)  # @6
        for i in range(1, n):  # @7
            if i > 1 and text[0] == '0':  # @8
                break  # @9
            for j in range(i + 1, n):  # @11
                if n - j < max(i, j - i):  # @12
                    break  # @13
                if j > i + 1 and text[i] == '0':  # @15
                    break  # @16
                a = text[:i]  # @18
                b = text[i:j]  # @19
                pos = j  # @20
                while pos < n:  # @21
                    total = self.addText(a, b)  # @22
                    if pos + len(total) > n or text[pos:pos + len(total)] != total:  # @23
                        break  # @24
                    pos += len(total)  # @26
                    a = b  # @27
                    b = total  # @28
                if pos == n:  # @30
                    return True  # @31
        return False  # @35

    def addText(self, a: str, b: str) -> str:  # @38
        i = len(a) - 1  # @39
        j = len(b) - 1  # @40
        carry = 0  # @41
        digits = []  # @42
        while i >= 0 or j >= 0 or carry > 0:  # @43
            total = carry  # @44
            if i >= 0:  # @45
                total += int(a[i])  # @46
                i -= 1  # @47
            if j >= 0:  # @49
                total += int(b[j])  # @50
                j -= 1  # @51
            digits.append(chr(48 + total % 10))  # @53
            carry = total // 10  # @54
        backward = ''.join(digits)  # @56
        return backward[::-1]  # @57
# %%
def solve(data, s):
    text = data.line()
    data.check(3 <= len(text) and len(text) <= 35, "text 长度应在 3 到 35 之间。")
    for symbol in text:
        data.check(symbol in "0123456789", "请对照题目限定的字符范围输入。")
    return s.isAdditiveNumber(text)
