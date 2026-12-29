class Solution:  # @4 把解法和辅助方法放在同一类中。
    def myAtoi(self, s: str) -> int:  # @5
        n, i = len(s), 0  # @6
        while i < n and s[i] == ' ':  # @7
            i += 1  # @8
        sign = 1  # @10
        if i < n and (s[i] == '+' or s[i] == '-'):  # @11
            sign = -1 if s[i] == '-' else 1  # @12
            i += 1  # @13
        limit = 2147483648 if sign < 0 else 2147483647  # @15
        value = 0  # @16 先按非负数累积，各位处理完后再恢复符号。
        while i < n and s[i] >= '0' and s[i] <= '9':  # @17
            digit = ord(s[i]) - ord('0')  # @18
            if value > limit // 10 or (value == limit // 10 and digit > limit % 10):  # @19
                return (sign * limit)  # @20
            value = value * 10 + digit  # @22
            i += 1  # @23
        return (sign * value)  # @25
# %%
def solve(data, s):
    x = data.line()
    data.check(re.fullmatch('[ -~]{0,200}', x), '请输入最多 200 个可打印 ASCII 字符')
    return s.myAtoi(x)
