class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def calculate(self, expr: str) -> int:  # @5
        saved = []  # @6
        total = 0  # @7
        sign = 1  # @8
        i = 0  # @9
        while i < len(expr):  # @10
            token = expr[i]  # @11
            if token == '(':  # @12
                saved.append(total)  # @13
                saved.append(sign)  # @14
                total = 0  # @15
                sign = 1  # @16
            if token == ')':  # @18
                total *= saved[-1]  # @19
                saved.pop()  # @20
                total += saved[-1]  # @21
                saved.pop()  # @22
                sign = 1  # @23
            if token == '-':  # @25
                sign = -sign  # @26
            if ('0' <= token <= '9'):  # @28
                value = 0  # @29
                while i < len(expr) and ('0' <= expr[i] <= '9'):  # @30
                    value = value * 10 + int(expr[i])  # @31
                    i += 1  # @32
                total += sign * value  # @34
                sign = 1  # @35
            else:  # @36
                i += 1  # @37
        return total  # @40
# %%
def solve(data, s):
    expr = data.line()
    data.check(0 <= len(expr) and len(expr) <= 100, "expr 长度应在 0 到 100 之间。")
    for symbol in expr:
        data.check(symbol in "0123456789 +-()", "请对照题目限定的字符范围输入。")
    depth = 0
    want = True
    digits = 0
    for token in expr:
        if token == ' ':
            if digits > 0:
                digits = -1
            continue
        if ('0' <= token <= '9'):
            data.check(want or digits > 0, "相邻数字中间不能断开。")
            digits = max(0, digits) + 1
            data.check(digits <= 7, "每个数最多七位。")
            want = False
        else:
            digits = 0
            if token == '(':
                data.check(want, "左括号前需要运算符。")
                depth += 1
            else:
                if token == ')':
                    data.check(depth > 0 and not want, "右括号缺少匹配。")
                    depth -= 1
                else:
                    data.check(not want or token == '-', "一元符号只接受负号。")
                    want = True
    data.check(depth == 0 and not want, "请补全表达式。")
    return s.calculate(expr)
