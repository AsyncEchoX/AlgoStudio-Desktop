class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def reverseString(self, letters: list[str]) -> str:  # @5
        stack = []  # @6
        for ch in letters:  # @7
            stack.append(ch)  # @8
        if len(stack) == 0:  # @10
            return ""  # @11
        for i in range(len(letters)):  # @13
            letters[i] = stack[-1]  # @14
            stack.pop()  # @15
        return ''.join(letters)  # @17
# %%
def solve(data, s):
    letters = list(data.line())
    data.check(0 <= len(letters) and len(letters) <= 80, "letters 长度应在 0 到 80 之间。")
    for symbol in letters:
        data.check(32 <= ord(symbol) and ord(symbol) <= 126, "请对照题目限定的字符范围输入。")
    return s.reverseString(letters)
