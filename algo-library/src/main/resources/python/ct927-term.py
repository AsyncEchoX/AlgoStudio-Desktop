class Solution:  # @4 封装本题解法。
    def clumsy(self,n):  # @5
        term = n  # @6
        total = 0  # @7
        for x in range(n-1,0,-1):  # @8
            op = (n-1-x)%4  # @9
            if op==0:  # @10
                term *= x  # @11
            elif op==1:  # @12
                term = term//x if term>=0 else -((-term)//x)  # @13
            else:  # @14
                total += term  # @15
                term = x if op==2 else -x  # @16
        return total+term  # @19
# %%
def solve(data,s):
    return s.clumsy(data.range(data.num(),1,100))
