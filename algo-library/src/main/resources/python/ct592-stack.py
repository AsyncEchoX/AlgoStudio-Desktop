class Solution:  # @4 封装本题解法。
    def scoreOfParentheses(self, s):  # @5
        score = 0  # @6
        stack = []  # @7
        for c in s:  # @8
            if c == '(':  # @9
                stack.append(score)  # @10
                score = 0  # @11
            else:  # @12
                outer = stack.pop()  # @13
                score = outer + max(1, 2 * score)  # @14
        return score  # @17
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
