class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def numDecodings(self, digits: str) -> int:  # @5
        older = 1  # @6
        prev = 0 if digits[0] == '0' else 1  # @7
        for i in range(1, len(digits)):  # @8
            ways = prev if digits[i] != '0' else 0  # @9
            pair = int(digits[i - 1]) * 10 + int(digits[i])  # @10
            if 10 <= pair and pair <= 26:  # @11
                ways += older  # @12
            older = prev  # @14
            prev = ways  # @15
        return prev  # @17
# %%
def solve(data, s):
    digits = data.line()
    data.check(1 <= len(digits) and len(digits) <= 44, "digits 长度应在 1 到 44 之间。")
    for symbol in digits:
        data.check(symbol in "0123456789", "请对照题目限定的字符范围输入。")
    return s.numDecodings(digits)
