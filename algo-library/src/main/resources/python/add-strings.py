class Solution:  # @4 把解法和辅助方法放在同一类中。
    def addStrings(self, a: str, b: str) -> str:  # @5
        i, j = len(a) - 1, len(b) - 1  # @6
        carry = 0  # @7
        out = []  # @8
        while i >= 0 or j >= 0 or carry != 0:  # @9
            x = ord(a[i]) - ord('0') if i >= 0 else 0  # @10
            if i >= 0:  # @- 判断 i >= 0，成立时执行下方缩进语句。
                i -= 1  # @- 更新 i，供下一步使用。
            y = ord(b[j]) - ord('0') if j >= 0 else 0  # @11
            if j >= 0:  # @- 判断 j >= 0，成立时执行下方缩进语句。
                j -= 1  # @- 更新 j，供下一步使用。
            subtotal = x + y + carry  # @12
            out.append(chr(ord('0') + subtotal % 10))  # @13
            carry = subtotal // 10  # @14
        out.reverse()  # @16
        return ''.join(out)  # @17
# %%
def solve(data, s):
    a = data.line()
    b = data.line()
    for x in [a, b]:
        data.check(re.fullmatch('0|[1-9][0-9]{0,119}', x), '请输入 1 至 120 位十进制数，非零数不能带前导零')
    return s.addStrings(a, b)
