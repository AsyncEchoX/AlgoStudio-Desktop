class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def removeDuplicates(self, text: str) -> str:  # @5
        stack = []  # @6
        for ch in text:  # @7
            if len(stack) > 0 and stack[len(stack) - 1] == ch:  # @8
                stack.pop()  # @9
            else:  # @10
                stack.append(ch)  # @11
        return ''.join(stack)  # @14
# %%
def solve(data, s):
    text = data.line()
    data.check(0 <= len(text) and len(text) <= 64, "text 长度应在 0 到 64 之间。")
    for symbol in text:
        data.check(symbol in "abcdefghijklmnopqrstuvwxyz", "请对照题目限定的字符范围输入。")
    return s.removeDuplicates(text)
