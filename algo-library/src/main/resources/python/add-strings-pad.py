class Solution:  # @4 把解法和辅助方法放在同一类中。
    def addStrings(self, a: str, b: str) -> str:  # @5
        n = max(len(a), len(b))  # @6
        x = '0' * (n - len(a)) + a  # @7
        y = '0' * (n - len(b)) + b  # @8
        digits = ['\0'] * (n + 1)  # @9
        carry = 0  # @10
        for i in range(n - 1, -1, -1):  # @11
            subtotal = ord(x[i]) - ord('0') + ord(y[i]) - ord('0') + carry  # @12
            digits[i + 1] = chr(ord('0') + subtotal % 10)  # @13
            carry = subtotal // 10  # @14
        digits[0] = chr(ord('0') + carry)  # @16
        return ''.join(digits[1 - carry:1 - carry + n + carry])  # @17
# %%
def solve(data, s):
    a = data.line()
    b = data.line()
    for x in [a, b]:
        data.check(re.fullmatch('0|[1-9][0-9]{0,119}', x), '请输入 1 至 120 位十进制数，非零数不能带前导零')
    return s.addStrings(a, b)
