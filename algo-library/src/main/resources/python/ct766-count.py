class Solution:  # @4 封装本题解法。
    def maxDepth(self,s):  # @5
        best = 0  # @6
        d = 0  # @7
        for i in range(len(s)):  # @8
            c = s[i]  # @9
            if c=='(':  # @10
                d += 1  # @11
                best=max(best,d)  # @12
            elif c==')':  # @13
                d -= 1  # @14
        return best  # @17
# %%
def solve(data,s):
    a=data.line()
    data.check(1<=len(a)<=100 and all(c in "-0123456789+*/()" for c in a),"需要 1 至 100 个数字、运算符或括号。")
    d=0
    for c in a:
        d+=(c=="(")-(c==")")
        data.check(d>=0,"多余的右括号。")
    data.check(d==0,"括号不匹配。")
    return s.maxDepth(a)
