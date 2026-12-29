class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def reverseWords(self, text: str) -> str:  # @5
        stack = []  # @6
        out = []  # @7
        for i in range(len(text) + 1):  # @8
            if i < len(text) and text[i] != ' ':  # @9
                stack.append(text[i])  # @10
                continue  # @11
            while len(stack) > 0:  # @13
                out.append(stack[-1])  # @14
                stack.pop()  # @15
            if i < len(text):  # @17
                out.append(' ')  # @18
        return ''.join(out)  # @21
# %%
def solve(data, s):
    text = data.line()
    data.check(0 <= len(text) and len(text) <= 80, "text 长度应在 0 到 80 之间。")
    for symbol in text:
        data.check(32 <= ord(symbol) and ord(symbol) <= 126, "请对照题目限定的字符范围输入。")
    return s.reverseWords(text)
