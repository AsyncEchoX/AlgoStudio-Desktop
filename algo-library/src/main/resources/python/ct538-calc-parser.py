class Solution:  # @4 把解法和辅助方法放在同一类中。
    def __init__(self):  # @- 初始化当前实例的独立状态。
        self.i = 0  # @5

    def calculate(self, s: str) -> int:  # @6
        self.i = 0  # @7
        subtotal = self.term(s, 1)  # @8
        while self.i < len(s):  # @9
            op = s[self.i]  # @10
            self.i += 1  # @- 更新 self.i，供下一步使用。
            if op != '+' and op != '-':  # @11
                raise ValueError('需要加号或减号')  # @- 输入校验未通过，需要加号或减号。
            next = self.term(s, 1 if op == '+' else -1)  # @12
            subtotal += next  # @13
        if subtotal < (-2**31) or subtotal > (2**31 - 1):  # @15
            raise ValueError('结果越界')  # @- 输入校验未通过，结果越界。
        return subtotal  # @16

    def term(self, s: str, sign: int) -> int:  # @18
        value = sign * self.number(s)  # @19
        while True:  # @20
            self.skip(s)  # @21
            if self.i == len(s) or (s[self.i] != '*' and s[self.i] != '/'):  # @22
                return value  # @23
            op = s[self.i]  # @25
            self.i += 1  # @- 更新 self.i，供下一步使用。
            num = self.number(s)  # @26
            if op == '/' and num == 0:  # @27
                raise ValueError('除数不能为 0')  # @- 输入校验未通过，除数不能为 0。
            value = value * num if op == '*' else int(value / num)  # @28
            if value < (-2**31) or value > (2**31 - 1):  # @29
                raise ValueError('中间项越界')  # @- 输入校验未通过，中间项越界。

    def skip(self, s: str) -> None:  # @32
        while self.i < len(s) and s[self.i] == ' ':  # @33
            self.i += 1  # @34

    def number(self, s: str) -> int:  # @37
        self.skip(s)  # @38
        if self.i == len(s) or s[self.i] < '0' or s[self.i] > '9':  # @39
            raise ValueError('此处需要数字')  # @- 输入校验未通过，此处需要数字。
        num = 0  # @40
        while self.i < len(s) and s[self.i] >= '0' and s[self.i] <= '9':  # @41
            num = num * 10 + ord(s[self.i]) - ord('0')  # @42
            self.i += 1  # @- 更新 self.i，供下一步使用。
            if num > (2**31 - 1):  # @43
                raise ValueError('数值过大')  # @- 输入校验未通过，数值过大。
        return num  # @45
# %%
def solve(data, s):
    x = data.line()
    data.check(len(x) <= 128, '最多 128 个字符')
    return s.calculate(x)
