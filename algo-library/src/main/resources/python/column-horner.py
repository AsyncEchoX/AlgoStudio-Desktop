class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def titleToNumber(self, column: str) -> int:  # @5
        number = 0  # @6
        for ch in column:  # @7
            value = ord(ch) - 64  # @8
            number = number * 26 + value  # @9
        return number  # @11
# %%
def solve(data, s):
    column = data.line()
    data.check(1 <= len(column) and len(column) <= 7, "column 长度应在 1 到 7 之间。")
    for symbol in column:
        data.check(symbol in "ABCDEFGHIJKLMNOPQRSTUVWXYZ", "请对照题目限定的字符范围输入。")
    data.check(len(column) < 7 or column <= "FXSHRXW", "列号不能超过 2147483647。")
    return s.titleToNumber(column)
