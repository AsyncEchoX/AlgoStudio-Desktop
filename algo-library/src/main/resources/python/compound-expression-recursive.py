class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def calculate(self, text: str) -> int:  # @5
        cursor = [0] * 1  # @6
        result = self.evaluate(text, cursor)  # @7
        return result  # @8

    def evaluate(self, text: str, cursor: list[int]) -> int:  # @11
        total = 0  # @12
        term = 0  # @13
        op = '+'  # @14
        while cursor[0] < len(text):  # @15
            ch = text[cursor[0]]  # @16
            cursor[0] += 1  # @17
            if ch == ' ':  # @18
                continue  # @19
            if ch == ')':  # @21
                break  # @22
            if ch in "+-*/":  # @24
                op = ch  # @25
                continue  # @26
            value = 0  # @28
            if ch == '(':  # @29
                value = self.evaluate(text, cursor)  # @30
            else:  # @31
                value = int(ch)  # @32
                while cursor[0] < len(text) and ('0' <= text[cursor[0]] <= '9'):  # @33
                    value = value * 10 + int(text[cursor[0]])  # @34
                    cursor[0] += 1  # @35
            if op == '+' or op == '-':  # @38
                total += term  # @39
                term = value if op == '+' else -value  # @40
            if op == '*':  # @42
                term *= value  # @43
            if op == '/':  # @45
                if not (value != 0): raise ValueError("除数不能为零。")  # @46
                term = int(term / value)  # @47
        return total + term  # @50
# %%
def solve(data, s):
    text = data.line()
    data.check(1 <= len(text) and len(text) <= 64, "text 长度应在 1 到 64 之间。")
    for symbol in text:
        data.check(symbol in "0123456789+-*/() ", "请对照题目限定的字符范围输入。")
    depthIn = 0
    need = True
    numberPart = False
    digitsIn = 0
    for chIn in text:
        if chIn == ' ':
            numberPart = False
            continue
        if ('0' <= chIn <= '9'):
            data.check(need or numberPart, "相邻整数之间需要运算符。")
            need = False
            numberPart = True
            digitsIn += 1
            continue
        numberPart = False
        if chIn == '(':
            data.check(need, "左括号之前缺少运算符。")
            depthIn += 1
        else:
            if chIn == ')':
                data.check(not need and depthIn > 0, "括号不匹配或括号内不完整。")
                depthIn -= 1
            else:
                data.check(not need, "运算符前需要数字或右括号。")
                need = True
    data.check(digitsIn <= 9 and not need and depthIn == 0, "最多 9 个数字字符，表达式须完整且括号配对。")
    return s.calculate(text)
