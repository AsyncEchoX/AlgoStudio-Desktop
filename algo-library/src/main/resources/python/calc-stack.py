from collections import deque  # @- 双端队列 deque 的两端都支持常数时间的插入与删除。


class Solution:  # @4 把解法和辅助方法放在同一类中。
    def __init__(self):  # @- 初始化当前实例的独立状态。
        self.i = 0  # @5

    def calculate(self, s: str) -> int:  # @6
        self.i = 0  # @7
        st = deque()  # @8
        op = '+'  # @9
        while True:  # @10
            num = self.number(s)  # @11
            value = num  # @12
            if op == '-':  # @13
                value = -num  # @14
            elif op == '*' or op == '/':  # @15
                if op == '/' and num == 0:  # @16
                    raise ValueError('除数不能为 0')  # @- 输入校验未通过，除数不能为 0。
                prev = st.pop()  # @17
                value = prev * num if op == '*' else int(prev / num)  # @18 用 int 截去商的小数部分。负数用 // 会向下取整，结果可能不同。
            if value < (-2**31) or value > (2**31 - 1):  # @20
                raise ValueError('中间项越界')  # @- 输入校验未通过，中间项越界。
            st.append(value)  # @21
            self.skip(s)  # @22
            if self.i == len(s):  # @23
                break  # @24
            op = s[self.i]  # @26
            self.i += 1  # @- 更新 self.i，供下一步使用。
            if op != '+' and op != '-' and op != '*' and op != '/':  # @27
                raise ValueError('需要运算符')  # @- 输入校验未通过，需要运算符。
        subtotal = 0  # @29
        for item in st:  # @30
            subtotal += item  # @31
        if subtotal < (-2**31) or subtotal > (2**31 - 1):  # @33
            raise ValueError('结果越界')  # @- 输入校验未通过，结果越界。
        return subtotal  # @34

    def skip(self, s: str) -> None:  # @36
        while self.i < len(s) and s[self.i] == ' ':  # @37
            self.i += 1  # @38

    def number(self, s: str) -> int:  # @41
        self.skip(s)  # @42
        if self.i == len(s) or s[self.i] < '0' or s[self.i] > '9':  # @43
            raise ValueError('此处需要数字')  # @- 输入校验未通过，此处需要数字。
        num = 0  # @44
        while self.i < len(s) and s[self.i] >= '0' and s[self.i] <= '9':  # @45
            num = num * 10 + ord(s[self.i]) - ord('0')  # @46
            self.i += 1  # @- 更新 self.i，供下一步使用。
            if num > (2**31 - 1):  # @47
                raise ValueError('数值过大')  # @- 输入校验未通过，数值过大。
        return num  # @49
# %%
def solve(data, s):
    x = data.line()
    data.check(len(x) <= 128, '最多 128 个字符')
    return s.calculate(x)
