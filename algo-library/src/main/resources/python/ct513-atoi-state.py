class Solution:  # @4 把解法和辅助方法放在同一类中。
    def myAtoi(self, s: str) -> int:  # @5
        next = [[0, 1, 2, 3], [3, 3, 2, 3], [3, 3, 2, 3], [3, 3, 3, 3]]  # @6
        state, sign = 0, 1  # @7
        magnitude = 0  # @8 先积累绝对值，负数允许比正数多取一个单位。
        for i in range(len(s)):  # @9
            c = s[i]  # @10
            kind = 0 if c == ' ' else 1 if c == '+' or c == '-' else 2 if c >= '0' and c <= '9' else 3  # @11
            state = next[state][kind]  # @12
            if state == 3:  # @13
                break  # @14
            if state == 1:  # @16
                sign = -1 if c == '-' else 1  # @17
            elif state == 2:  # @18
                digit = ord(c) - ord('0')  # @19
                limit = 2147483648 if sign < 0 else 2147483647  # @20
                if magnitude > (limit - digit) // 10:  # @21
                    return (-2**31) if sign < 0 else (2**31 - 1)  # @22
                magnitude = magnitude * 10 + digit  # @24
        return (sign * magnitude)  # @27
# %%
def solve(data, s):
    x = data.line()
    data.check(re.fullmatch('[ -~]{0,200}', x), '请输入最多 200 个可打印 ASCII 字符')
    return s.myAtoi(x)
