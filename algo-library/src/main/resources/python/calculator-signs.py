class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def calculate(self, expr: str) -> int:  # @5
        signs = []  # @6
        signs.append(1)  # @7
        sign = 1  # @8
        ans = 0  # @9
        i = 0  # @10
        while i < len(expr):  # @11
            ch = expr[i]  # @12
            if ('0' <= ch <= '9'):  # @13
                number = 0  # @14
                while i < len(expr) and ('0' <= expr[i] <= '9'):  # @15
                    number = number * 10 + int(expr[i])  # @16
                    i += 1  # @17
                ans += signs[-1] * sign * number  # @19
                sign = 1  # @20
                continue  # @21
            if ch == '-':  # @23
                sign = -sign  # @24
            if ch == '(':  # @26
                signs.append(signs[-1] * sign)  # @27
                sign = 1  # @28
            if ch == ')':  # @30
                signs.pop()  # @31
            i += 1  # @33
        return ans  # @35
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
