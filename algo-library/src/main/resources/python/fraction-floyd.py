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
        slow = rem * 10 % b  # @16
        fast = slow * 10 % b  # @17
        while slow != fast:  # @18
            slow = slow * 10 % b  # @19
            fast = fast * 100 % b  # @20
        while rem != slow:  # @22
            digits.append(chr((rem * 10 // b) + 48))  # @23
            rem = rem * 10 % b  # @24
            slow = slow * 10 % b  # @25
        if rem != 0:  # @27
            digits.append('(')  # @28
            while True:  # @29
                digits.append(chr((rem * 10 // b) + 48))  # @30
                rem = rem * 10 % b  # @31
                if rem == slow:  # @32
                    break  # @33
            digits.append(')')  # @36
        return prefix + ''.join(digits)  # @38
# %%
def solve(data, s):
    numerator = data.num()
    denominator = data.num()
    data.check(denominator != 0 and abs(denominator) <= 500, "分母不能为零，绝对值不超过 500。")
    return s.fractionToDecimal(numerator, denominator)
