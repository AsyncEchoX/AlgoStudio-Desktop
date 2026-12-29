class Solution:  # @4 封装本题解法。
    def isFlipedString(self,a,b):  # @5
        n = len(a)  # @6
        if n!=len(b):  # @7
            return False  # @8
        both = a+a  # @10
        ok = b in both  # @11
        return ok  # @12
# %%
def solve(data,s):
    a=data.line()
    data.check(len(a)<=40 and all(32<=ord(c)<=126 for c in a),"请输入至多 40 个可打印 ASCII 字符。")
    b=data.line()
    data.check(len(b)<=40 and all(32<=ord(c)<=126 for c in b),"请输入至多 40 个可打印 ASCII 字符。")
    return s.isFlipedString(a,b)
