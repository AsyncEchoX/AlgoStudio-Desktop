class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def evalRPN(self, tokens: list[str]) -> int:  # @5
        stack = []  # @6
        for token in tokens:  # @7
            if token != "+" and token != "-" and token != "*" and token != "/":  # @8
                stack.append(int(token))  # @9
                continue  # @10
            b = stack[-1]  # @12
            stack.pop()  # @13
            a = stack[-1]  # @14
            stack.pop()  # @15
            if token == "+":  # @16
                stack.append(a + b)  # @17
            if token == "-":  # @19
                stack.append(a - b)  # @20
            if token == "*":  # @22
                stack.append(a * b)  # @23
            if token == "/":  # @25
                stack.append(int(a / b))  # @26
        return stack[-1]  # @29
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
