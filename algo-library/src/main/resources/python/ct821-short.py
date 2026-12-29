class Solution:  # @4 封装本题解法。
    def sumNums(self,n):  # @5
        total = [0]  # @6
        self.visit(n,total)  # @7
        return total[0]  # @8
    def visit(self,k,total):  # @10
        nxt = k-1  # @11
        total[0] += k  # @12
        done = nxt==0 or self.visit(nxt,total)  # @13
        return done  # @14
# %%
def solve(data,s):
    return s.sumNums(data.range(data.num(),1,100))
