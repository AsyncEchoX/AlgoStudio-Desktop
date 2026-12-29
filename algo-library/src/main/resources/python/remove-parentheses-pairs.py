class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def minRemoveToMakeValid(self, text: str) -> str:  # @5
        stack = []  # @6
        drop = [False] * (len(text))  # @7
        for i in range(len(text)):  # @8
            if text[i] == '(':  # @9
                stack.append(i)  # @10
            if text[i] == ')':  # @12
                if len(stack) > 0:  # @13
                    stack.pop()  # @14
                else:  # @15
                    drop[i] = True  # @16
        for pos in stack:  # @20
            drop[pos] = True  # @21
        out = []  # @23
        for i in range(len(text)):  # @24
            if not drop[i]:  # @25
                out.append(text[i])  # @26
        return ''.join(out)  # @29
# %%
def solve(data, s):
    text = data.line()
    data.check(0 <= len(text) and len(text) <= 64, "text 长度应在 0 到 64 之间。")
    for symbol in text:
        data.check(symbol in "abcdefghijklmnopqrstuvwxyz()", "请对照题目限定的字符范围输入。")
    return s.minRemoveToMakeValid(text)
