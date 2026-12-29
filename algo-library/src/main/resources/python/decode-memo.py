class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def numDecodings(self, digits: str) -> int:  # @5
        memo = [0] * (len(digits))  # @6
        memo[:] = [-1] * len(memo)  # @7
        ways = self.solveFrom(digits, 0, memo)  # @8
        return ways  # @9

    def solveFrom(self, digits: str, pos: int, memo: list[int]) -> int:  # @12
        if pos == len(digits):  # @13
            return 1  # @14
        if digits[pos] == '0':  # @16
            return 0  # @17
        if memo[pos] >= 0:  # @19
            return memo[pos]  # @20
        total = self.solveFrom(digits, pos + 1, memo)  # @22
        if pos + 1 < len(digits) and int(digits[pos]) * 10 + int(digits[pos + 1]) <= 26:  # @23
            total += self.solveFrom(digits, pos + 2, memo)  # @24
        memo[pos] = total  # @26
        return total  # @27
# %%
def solve(data, s):
    digits = data.line()
    data.check(1 <= len(digits) and len(digits) <= 44, "digits 长度应在 1 到 44 之间。")
    for symbol in digits:
        data.check(symbol in "0123456789", "请对照题目限定的字符范围输入。")
    return s.numDecodings(digits)
