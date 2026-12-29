class Solution:  # @4 封装本题解法。
    def scoreOfParentheses(self, s):  # @5
        score = 0  # @6
        depth = 0  # @7
        for i in range(len(s)):  # @8
            if s[i] == '(':  # @9
                depth += 1  # @10
            else:  # @11
                depth -= 1  # @12
                if s[i - 1] == '(':  # @13
                    score += 1 << depth  # @14
        return score  # @18
# %%
def solve(data,s):
    a=data.line()
    data.check(2<=len(a)<=50 and set(a)<=set("()"),"需 2 至 50 个圆括号。")
    d=0
    for c in a:
        d += 1 if c=="(" else -1
        data.check(d>=0,"缺少左括号。")
    data.check(d==0,"括号不配对。")
    return s.scoreOfParentheses(a)
