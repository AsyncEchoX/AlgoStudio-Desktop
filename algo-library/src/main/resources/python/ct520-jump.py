class Solution:  # @4 封装本题解法。
    def reverseParentheses(self, s: str) -> str:  # @5
        n = len(s)  # @6
        mate = [0] * n  # @7
        openings = []  # @8
        for j in range(n):  # @9
            c = s[j]  # @10
            if c == '(':  # @11
                openings.append(j)  # @12
            elif c == ')':  # @13
                left = openings.pop()  # @14
                mate[left] = j  # @15
                mate[j] = left  # @16
        out = []  # @19
        i = 0  # @20
        dir = 1  # @21
        while 0 <= i < n:  # @22
            c = s[i]  # @23
            if c in '()':  # @24
                i = mate[i]  # @25
                dir = -dir  # @26
            else:  # @27
                out.append(c)  # @28
            i += dir  # @30
        return ''.join(out)  # @32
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
