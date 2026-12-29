class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def romanToInt(self, text: str) -> int:  # @5
        symbols = "IVXLCDM"  # @6
        values = [1, 5, 10, 50, 100, 500, 1000]  # @7
        last = 0  # @8
        total = 0  # @9
        for i in range(len(text) - 1, -1, -1):  # @10
            value = values[symbols.find(text[i])]  # @11
            if value < last:  # @12
                total -= value  # @13
            else:  # @14
                total += value  # @15
            last = value  # @17
        return total  # @19
# %%
def solve(data, s):
    text = data.line()
    data.check(1 <= len(text) and len(text) <= 15, "text 长度应在 1 到 15 之间。")
    for symbol in text:
        data.check(symbol in "IVXLCDM", "请对照题目限定的字符范围输入。")
    values = [1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1]
    forms = ["M", "CM", "D", "CD", "C", "XC", "L", "XL", "X", "IX", "V", "IV", "I"]
    restIn = text
    sumIn = 0
    for iIn in range(len(values)):
        while restIn.startswith(forms[iIn]):
            sumIn += values[iIn]
            restIn = restIn[len(forms[iIn]):]
    data.check((1 <= sumIn and sumIn <= 3999) and len(restIn) == 0, "罗马数字格式不正确。")
    ones = ["", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX"]
    tens = ["", "X", "XX", "XXX", "XL", "L", "LX", "LXX", "LXXX", "XC"]
    hundreds = ["", "C", "CC", "CCC", "CD", "D", "DC", "DCC", "DCCC", "CM"]
    thousands = ["", "M", "MM", "MMM"]
    data.check(thousands[sumIn // 1000] + hundreds[sumIn // 100 % 10] + tens[sumIn // 10 % 10] + ones[sumIn % 10] == text, "应使用规范罗马数字。")
    return s.romanToInt(text)
