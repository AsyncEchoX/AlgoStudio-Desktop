class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def compressString(self, text: str) -> str:  # @5
        out = []  # @6
        start = 0  # @7
        while start < len(text):  # @8
            end = start + 1  # @9
            while end < len(text) and text[end] == text[start]:  # @10
                end += 1  # @11
            out.append(text[start])  # @13
            count = str(end - start)  # @14
            for ch in count:  # @15
                out.append(ch)  # @16
            if len(out) >= len(text):  # @18
                return text  # @19
            start = end  # @21
        return ''.join(out)  # @23
# %%
def solve(data, s):
    text = data.line()
    data.check(0 <= len(text) and len(text) <= 100, "text 长度应在 0 到 100 之间。")
    for symbol in text:
        data.check(symbol in "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ", "请对照题目限定的字符范围输入。")
    return s.compressString(text)
