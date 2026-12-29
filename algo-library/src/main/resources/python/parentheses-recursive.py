class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def diffWaysToCompute(self, expression: str) -> list[int]:  # @5
        result = self.divide(expression, 0, len(expression))  # @6
        return result  # @7

    def divide(self, text: str, left: int, right: int) -> list[int]:  # @10
        result = []  # @11
        for i in range(left, right):  # @12
            op = text[i]  # @13
            if '0' <= op and op <= '9':  # @14
                continue  # @15
            first = self.divide(text, left, i)  # @17
            second = self.divide(text, i + 1, right)  # @18
            for a in first:  # @19
                for b in second:  # @20
                    value = self.applyOp(a, b, op)  # @21
                    result.append(value)  # @22
        if len(result) == 0:  # @26
            result.append(int(text[left:right]))  # @27
        return result  # @29

    def applyOp(self, a: int, b: int, op: str) -> int:  # @32
        if op == '+':  # @33
            return a + b  # @34
        if op == '-':  # @36
            return a - b  # @37
        return a * b  # @39
# %%
def solve(data, s):
    expression = data.line()
    data.check(1 <= len(expression) and len(expression) <= 17, "expression 长度应在 1 到 17 之间。")
    for symbol in expression:
        data.check(symbol in "0123456789+-*", "请对照题目限定的字符范围输入。")
    countIn = 0
    pIn = 0
    while pIn < len(expression):
        startIn = pIn
        while pIn < len(expression) and ('0' <= expression[pIn] and expression[pIn] <= '9'):
            pIn += 1
        data.check((1 <= pIn - startIn and pIn - startIn <= 2) and (pIn == startIn + 1 or expression[startIn] != '0'), "请输入 0 至 99 的整数，数字间用一个运算符连接。")
        countIn += 1
        if pIn < len(expression):
            pIn += 1
            data.check(pIn < len(expression), "表达式不能以运算符结束。")
    data.check(countIn <= 6, "至多包含六个数字。")
    return s.diffWaysToCompute(expression)
