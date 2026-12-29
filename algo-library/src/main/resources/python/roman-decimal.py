class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def intToRoman(self, num: int) -> str:  # @5
        ones = ["", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX"]  # @6
        tens = ["", "X", "XX", "XXX", "XL", "L", "LX", "LXX", "LXXX", "XC"]  # @7
        hundreds = ["", "C", "CC", "CCC", "CD", "D", "DC", "DCC", "DCCC", "CM"]  # @8
        thousands = ["", "M", "MM", "MMM"]  # @9
        a = num // 1000  # @10
        b = num // 100 % 10  # @11
        c = num // 10 % 10  # @12
        d = num % 10  # @13
        return thousands[a] + hundreds[b] + tens[c] + ones[d]  # @14
# %%
def solve(data, s):
    num = data.num()
    data.check(1 <= num and num <= 3999, "num 取值为 1 至 3999。")
    return s.intToRoman(num)
