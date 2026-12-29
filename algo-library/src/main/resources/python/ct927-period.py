class Solution:  # @4 封装本题解法。
    def clumsy(self,n):  # @5
        base = [0,1,2,6,7]  # @6
        if n<=4:  # @7
            return base[n]  # @8
        r = n%4  # @10
        delta = [1,2,2,-1]  # @11
        return n+delta[r]  # @12
# %%
def solve(data,s):
    return s.clumsy(data.range(data.num(),1,100))
