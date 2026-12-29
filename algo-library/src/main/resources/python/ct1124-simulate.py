class Solution:  # @4 封装本题解法。
    def calculate(self,s):  # @5
        n=len(s)  # @6
        x=1  # @7
        y=0  # @8
        for i in range(n):  # @9
            if s[i]=='A':  # @10
                x=2*x+y  # @11
            else:  # @12
                y=2*y+x  # @13
        return x+y  # @16
# %%
def solve(data,s):
    s0=data.line()
    data.check(len(s0)<=10 and all(c in "AB" for c in s0),"请输入至多十个 A 或 B。")
    return s.calculate(s0)
