class Solution:  # @4 把解法和辅助方法放在同一类中。
    def __init__(self):  # @- 初始化当前实例的独立状态。
        self.i = 0  # @5


    def decodeString(self, s: str, limit: int = 100_000) -> str:  # @9
        self.i = 0  # @10
        result = self.parse(s, limit)  # @11
        if self.i != len(s):  # @12
            raise ValueError('右括号多余')  # @- 输入校验未通过，右括号多余。
        return result  # @13

    def parse(self, s: str, limit: int) -> str:  # @15
        out = []  # @16
        while self.i < len(s) and s[self.i] != ']':  # @17
            c = s[self.i]  # @18
            if c >= '0' and c <= '9':  # @19
                count = 0  # @20
                while self.i < len(s) and s[self.i] >= '0' and s[self.i] <= '9':  # @21
                    count = count * 10 + ord(s[self.i]) - ord('0')  # @22
                    self.i += 1  # @- 更新 self.i，供下一步使用。
                    if count < 1 or count > 300:  # @23
                        raise ValueError('倍数必须为 1 到 300 且不能有前导零')  # @- 输入校验未通过，倍数必须为 1 到 300 且不能有前导零。
                if self.i == len(s) or s[self.i] != '[':  # @25
                    raise ValueError('倍数必须紧接左括号')  # @- 输入校验未通过，倍数必须紧接左括号。
                self.i += 1  # @26
                part = self.parse(s, limit)  # @27
                if self.i == len(s):  # @28
                    raise ValueError('缺少右括号')  # @- 输入校验未通过，缺少右括号。
                self.i += 1  # @29
                if len(out) + count * len(part) > limit:  # @30
                    raise ValueError('展开结果过长')  # @- 输入校验未通过，展开结果过长。
                out.extend(part * count)  # @31
            else:  # @32
                if not c.isalpha() or len(out) == limit:  # @33
                    raise ValueError('需要合法字母且展开不能过长')  # @- 输入校验未通过，需要合法字母且展开不能过长。
                out.append(c)  # @34
                self.i += 1  # @35
        return ''.join(out)  # @38
# %%
def solve(data, s):
    text = data.line()
    data.check(len(text) <= 128, '编码长度最多为 128')
    return s.decodeString(text, 1024)
