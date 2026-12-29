class Solution:  # @4 封装本题解法。
    def numWaterBottles(self,n,k):  # @5
        total = n  # @6
        cost = k-1  # @7
        extra = (n-1)//cost  # @8
        total += extra  # @9
        return total  # @10
# %%
def solve(data,s):
    return s.numWaterBottles(data.range(data.num(),1,100),data.range(data.num(),2,100))
