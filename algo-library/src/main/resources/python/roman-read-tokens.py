class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def romanToInt(self, text: str) -> int:  # @5
        values = [1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1]  # @6
        forms = ["M", "CM", "D", "CD", "C", "XC", "L", "XL", "X", "IX", "V", "IV", "I"]  # @7
        table = {}  # @8
        for i in range(len(forms)):  # @9
            table[forms[i]] = values[i]  # @10
        total = 0  # @12
        pos = 0  # @13
        while pos < len(text):  # @14
            if pos + 1 < len(text) and text[pos:pos + 2] in table:  # @15
                total += table[text[pos:pos + 2]]  # @16
                pos += 2  # @17
            else:  # @18
                total += table[text[pos:pos + 1]]  # @19
                pos += 1  # @20
        return total  # @23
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
