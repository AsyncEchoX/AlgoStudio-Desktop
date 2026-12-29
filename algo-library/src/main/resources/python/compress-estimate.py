class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def compressString(self, text: str) -> str:  # @5
        length = 0  # @6
        run = 0  # @7
        for i in range(len(text)):  # @8
            run += 1  # @9
            if i + 1 == len(text) or text[i + 1] != text[i]:  # @10
                digits = str(run)  # @11
                length += 1 + len(digits)  # @12
                run = 0  # @13
        if length >= len(text):  # @16
            return text  # @17
        out = []  # @19
        for i in range(len(text)):  # @20
            run += 1  # @21
            if i + 1 == len(text) or text[i + 1] != text[i]:  # @22
                out.append(text[i])  # @23
                out.extend(str(run))  # @24
                run = 0  # @25
        return ''.join(out)  # @28
# %%
def solve(data, s):
    text = data.line()
    data.check(0 <= len(text) and len(text) <= 100, "text 长度应在 0 到 100 之间。")
    for symbol in text:
        data.check(symbol in "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ", "请对照题目限定的字符范围输入。")
    return s.compressString(text)
