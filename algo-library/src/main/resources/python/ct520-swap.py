class Solution:  # @4 封装本题解法。
    def reverseParentheses(self, s: str) -> str:  # @5
        out = []  # @6
        starts = []  # @7
        for i in range(len(s)):  # @8
            c = s[i]  # @9
            if c == '(':  # @10
                starts.append(len(out))  # @11
            elif c == ')':  # @12
                left = starts.pop()  # @13
                right = len(out) - 1  # @14
                while left < right:  # @15
                    hold = out[left]  # @16
                    out[left] = out[right]  # @17
                    out[right] = hold  # @18
                    left += 1  # @19
                    right -= 1  # @20
            else:  # @22
                out.append(c)  # @23
        return ''.join(out)  # @26
# %%
def solve(data, s):
    text = data.line()
    data.check(1 <= len(text) <= 80, "输入长度应为 1 至 80。")
    depth = 0
    for ch in text:
        if ch == '(':
            depth += 1
        elif ch == ')':
            depth -= 1
        else:
            data.check('a' <= ch <= 'z', "仅限小写字母与圆括号。")
        data.check(depth >= 0, "缺少左括号。")
    data.check(depth == 0, "缺少右括号。")
    return s.reverseParentheses(text)
