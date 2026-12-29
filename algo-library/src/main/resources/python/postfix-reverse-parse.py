class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def evalRPN(self, tokens: list[str]) -> int:  # @5
        cursor = [len(tokens) - 1]  # @6
        result = self.readValue(tokens, cursor)  # @7
        return result  # @8

    def readValue(self, tokens: list[str], cursor: list[int]) -> int:  # @11
        token = tokens[cursor[0]]  # @12
        cursor[0] -= 1  # @13
        if token != "+" and token != "-" and token != "*" and token != "/":  # @14
            return int(token)  # @15
        b = self.readValue(tokens, cursor)  # @17
        a = self.readValue(tokens, cursor)  # @18
        if token == "+":  # @19
            return a + b  # @20
        if token == "-":  # @22
            return a - b  # @23
        if token == "*":  # @25
            return a * b  # @26
        return int(a / b)  # @28
# %%
def solve(data, s):
    tokens = data.words()
    data.check(1 <= len(tokens) and len(tokens) <= 63, "表达式应为 1 至 63 个词元。")
    numsIn = []
    for tokenIn in tokens:
        if tokenIn == "+" or tokenIn == "-" or tokenIn == "*" or tokenIn == "/":
            data.check(len(numsIn) >= 2, "操作符前缺少操作数。")
            rightIn = numsIn[-1]
            numsIn.pop()
            leftIn = numsIn[-1]
            numsIn.pop()
            resultIn = leftIn + rightIn
            if tokenIn == "-":
                resultIn = leftIn - rightIn
            if tokenIn == "*":
                resultIn = leftIn * rightIn
            if tokenIn == "/":
                data.check(rightIn != 0, "除数不能为零。")
                resultIn = int(leftIn / rightIn)
            data.check(-2147483648 <= resultIn and resultIn <= 2147483647, "中间值超出 32 位整数范围。")
            numsIn.append(resultIn)
        else:
            valueIn = data.integer(tokenIn)
            numsIn.append(valueIn)
    data.check(len(numsIn) == 1, "结束时应恰好剩一个结果。")
    return s.evalRPN(tokens)
