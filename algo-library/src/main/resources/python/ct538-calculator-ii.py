class Solution:  # @4 把解法和辅助方法放在同一类中。
    def calculate(self, s: str) -> int:  # @5
        subtotal, term = 0, 0  # @6 subtotal 累计已经结算的项，term 保留还可能参与乘除的最后一项。
        i, n = 0, len(s)  # @7
        op = '+'  # @8
        while True:  # @9
            while i < n and s[i] == ' ':  # @10
                i += 1  # @- 更新 i，供下一步使用。
            if i == n or s[i] < '0' or s[i] > '9':  # @11
                raise ValueError('此处需要数字')  # @- 输入校验未通过，此处需要数字。
            num = 0  # @12
            while i < n and s[i] >= '0' and s[i] <= '9':  # @13
                num = num * 10 + ord(s[i]) - ord('0')  # @14
                i += 1  # @- 更新 i，供下一步使用。
                if num > (2**31 - 1):  # @15 检查输入数字是否超出题目允许的最大正整数。
                    raise ValueError('数值过大')  # @- 输入校验未通过，数值过大。
            if op == '+' or op == '-':  # @17
                subtotal += term  # @18
                term = num if op == '+' else -num  # @19
            elif op == '*':  # @20
                term *= num  # @21
            else:  # @22
                if num == 0:  # @23
                    raise ValueError('除数不能为 0')  # @- 输入校验未通过，除数不能为 0。
                term = int(term / num)  # @24 在本课整数范围内，int 去掉小数部分，正负商都向零截断。
            if term < (-2**31) or term > (2**31 - 1):  # @26 Python 整数可以继续增长，这里按题目的 32 位范围检查当前项。
                raise ValueError('中间项越界')  # @- 输入校验未通过，中间项越界。
            while i < n and s[i] == ' ':  # @27
                i += 1  # @- 更新 i，供下一步使用。
            if i == n:  # @28
                break  # @- 结束当前循环，转到循环之后。
            op = s[i]  # @29
            i += 1  # @- 更新 i，供下一步使用。
            if '+-*/'.find(op) < 0:  # @30
                raise ValueError('需要运算符')  # @- 输入校验未通过，需要运算符。
        if subtotal + term < (-2**31) or subtotal + term > (2**31 - 1):  # @32
            raise ValueError('结果越界')  # @- 输入校验未通过，结果越界。
        return (subtotal + term)  # @33
# %%
def solve(data, s):
    x = data.line()
    data.check(len(x) <= 128, '最多 128 个字符')
    return s.calculate(x)
