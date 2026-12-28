class Solution:  # @4 把解法和辅助方法放在同一类中。
    def multiply(self, x: str, y: str) -> str:  # @5
        m, n = len(x), len(y)  # @6
        digits = [0] * (m + n)  # @7
        if x == '0' or y == '0':  # @8
            return '0'  # @9
        for i in range(m - 1, -1, -1):  # @11
            a = ord(x[i]) - ord('0')  # @12
            for j in range(n - 1, -1, -1):  # @13
                pos = i + j + 1  # @14
                digits[pos] += a * (ord(y[j]) - ord('0'))  # @15
        for i in range(m + n - 1, 0, -1):  # @18
            carry = digits[i] // 10  # @19
            digits[i - 1] += carry  # @20
            digits[i] %= 10  # @21
        out = []  # @23
        start = 1 if digits[0] == 0 else 0  # @24
        for i in range(start, len(digits)):  # @25
            out.append(chr(ord('0') + digits[i]))  # @- 将新元素追加到 out 末尾。
        return ''.join(out)  # @26
# %%
def solve(data, s):
    x = data.line()
    y = data.line()
    for a in [x, y]:
        data.check(re.fullmatch('0|[1-9][0-9]{0,199}', a), '两行各一个至多 200 位的非负整数，不能含多余前导零')
    return s.multiply(x, y)
