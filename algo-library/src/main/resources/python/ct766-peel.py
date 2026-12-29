class Solution:  # @4 封装本题解法。
    def maxDepth(self,s):  # @5
        best = 0  # @6
        pairs = "".join(c for c in s if c in "()")  # @7
        while pairs:  # @8
            next = pairs.replace("()","")  # @9
            pairs = next  # @10
            best += 1  # @11
        return best  # @13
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
