class Solution:  # @4 封装本题解法。
    def sumNums(self,n):  # @5
        total = [0]  # @6
        self.visit(n,n+1,total)  # @7
        return total[0] >> 1  # @8
    def visit(self,x,y,total):  # @10
        mask = -(y & 1)  # @11
        term = x & mask  # @12
        total[0] += term  # @13
        done = y==1 or self.visit(x<<1,y>>1,total)  # @14
        return done  # @15
# %%
def solve(data,s):
    return s.sumNums(data.range(data.num(),1,100))
