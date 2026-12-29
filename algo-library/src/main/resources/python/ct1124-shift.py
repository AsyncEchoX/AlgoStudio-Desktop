class Solution:  # @4 封装本题解法。
    def calculate(self,s):  # @5
        n=len(s)  # @6
        total=1<<n  # @7
        return total  # @8
# %%
def solve(data,s):
    s0=data.line()
    data.check(len(s0)<=10 and all(c in "AB" for c in s0),"请输入至多十个 A 或 B。")
    return s.calculate(s0)
