class Solution:  # @4 封装本题解法。
    def numWaterBottles(self,n,k):  # @5
        total = n  # @6
        empty = n  # @7
        while empty >= k:  # @8
            fresh = empty//k  # @9
            total += fresh  # @10
            empty = empty%k + fresh  # @11
        return total  # @13
# %%
def solve(data,s):
    return s.numWaterBottles(data.range(data.num(),1,100),data.range(data.num(),2,100))
