class Solution:  # @4 把解法和辅助方法放在同一类中。
    def multiply(self, a: str, b: str) -> str:  # @5
        m, n = len(a), len(b)  # @6
        if a == '0' or b == '0':  # @7
            return '0'  # @8
        out = ['\0'] * (m + n)  # @10
        carry = 0  # @11
        for k in range(m + n - 1):  # @12
            total = carry  # @13
            lo = max(0, k - n + 1)  # @14
            hi = min(k, m - 1)  # @15
            for i in range(lo, hi + 1):  # @16
                x = ord(a[m - 1 - i]) - ord('0')  # @17
                y = ord(b[n - 1 - (k - i)]) - ord('0')  # @18
                total += x * y  # @19
            out[m + n - 1 - k] = chr(ord('0') + total % 10)  # @21
            carry = total // 10  # @22
        out[0] = chr(ord('0') + carry)  # @24
        start = 1 if carry == 0 else 0  # @25
        return ''.join(out[start:])  # @26
# %%
def solve(data, s):
    x = data.line()
    y = data.line()
    for a in [x, y]:
        data.check(re.fullmatch('0|[1-9][0-9]{0,199}', a), '两行各一个至多 200 位的非负整数，不能含多余前导零')
    return s.multiply(x, y)
