class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def calculate(self, text: str) -> int:  # @5
        numbers = []  # @6
        ops = []  # @7
        i = 0  # @8
        while i < len(text):  # @9
            ch = text[i]  # @10
            if ('0' <= ch <= '9'):  # @11
                value = 0  # @12
                while i < len(text) and ('0' <= text[i] <= '9'):  # @13
                    value = value * 10 + int(text[i])  # @14
                    i += 1  # @15
                numbers.append(value)  # @17
                continue  # @18
            if ch == '(':  # @20
                ops.append(ch)  # @21
            else:  # @22
                if ch != ' ':  # @23
                    while len(ops) > 0 and ops[-1] != '(':  # @24
                        if ch in "*/" and ops[-1] in "+-":  # @25
                            break  # @26
                        self.reduceTop(numbers, ops)  # @28
                    if ch == ')':  # @30
                        ops.pop()  # @31
                    else:  # @32
                        ops.append(ch)  # @33
            i += 1  # @37
        while len(ops) > 0:  # @39
            self.reduceTop(numbers, ops)  # @40
        return numbers[0]  # @42

    def reduceTop(self, numbers: list[int], ops: list[str]) -> None:  # @45
        right = numbers[-1]  # @46
        numbers.pop()  # @47
        left = numbers[-1]  # @48
        numbers.pop()  # @49
        symbol = ops[-1]  # @50
        ops.pop()  # @51
        if symbol == '+':  # @52
            numbers.append(left + right)  # @53
        if symbol == '-':  # @55
            numbers.append(left - right)  # @56
        if symbol == '*':  # @58
            numbers.append(left * right)  # @59
        if symbol == '/':  # @61
            if not (right != 0): raise ValueError("除数不能为零。")  # @62
            numbers.append(int(left / right))  # @63
        return  # @65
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
