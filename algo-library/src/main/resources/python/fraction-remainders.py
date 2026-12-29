class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def fractionToDecimal(self, numerator: int, denominator: int) -> str:  # @5
        a = abs(numerator)  # @6
        b = abs(denominator)  # @7
        sign = "-" if a != 0 and (numerator < 0) != (denominator < 0) else ""  # @8
        prefix = sign + str(a // b)  # @9
        rem = a % b  # @10
        if rem == 0:  # @11
            return prefix  # @12
        prefix += "."  # @14
        digits = []  # @15
        positions = {}  # @16
        while rem != 0 and rem not in positions:  # @17
            positions[rem] = len(digits)  # @18
            rem *= 10  # @19
            digits.append(chr((rem // b) + 48))  # @20
            rem %= b  # @21
        text = ''.join(digits)  # @23
        if rem == 0:  # @24
            return prefix + text  # @25
        pivot = positions[rem]  # @27
        return prefix + text[:pivot] + "(" + text[pivot:] + ")"  # @28
# %%
def solve(data, s):
    numerator = data.num()
    denominator = data.num()
    data.check(denominator != 0 and abs(denominator) <= 500, "分母不能为零，绝对值不超过 500。")
    return s.fractionToDecimal(numerator, denominator)
