class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def diffWaysToCompute(self, expression: str) -> list[int]:  # @5
        numbers = []  # @6
        ops = []  # @7
        start = 0  # @8
        for i in range(len(expression) + 1):  # @9
            if i == len(expression) or expression[i] < '0' or expression[i] > '9':  # @10
                numbers.append(int(expression[start:i]))  # @11
                if i < len(expression):  # @12
                    ops.append(expression[i])  # @13
                start = i + 1  # @15
        n = len(numbers)  # @18
        dp = []  # @19
        for i in range(n):  # @20
            dp.append([])  # @21
            for j in range(n):  # @22
                dp[i].append([])  # @23
            dp[i][i].append(numbers[i])  # @25
        for length in range(2, n + 1):  # @27
            for left in range(n - length + 1):  # @28
                right = left + length - 1  # @29
                for split in range(left, right):  # @30
                    for a in dp[left][split]:  # @31
                        for b in dp[split + 1][right]:  # @32
                            value = self.applyOp(a, b, ops[split])  # @33
                            dp[left][right].append(value)  # @34
        return dp[0][n - 1]  # @40

    def applyOp(self, a: int, b: int, op: str) -> int:  # @43
        if op == '+':  # @44
            return a + b  # @45
        if op == '-':  # @47
            return a - b  # @48
        return a * b  # @50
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
