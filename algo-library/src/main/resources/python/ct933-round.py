class Solution:  # @4 封装本题解法。
    def distributeCandies(self,candies,people):  # @5
        out = [0]*people  # @6
        k = 1  # @7
        while candies>0:  # @8
            i = (k-1)%people  # @9
            give = min(k,candies)  # @10
            out[i] += give  # @11
            candies -= give  # @12
            k += 1  # @13
        return out  # @15
# %%
def solve(data,s):
    return s.distributeCandies(data.range(data.num(),1,500),data.range(data.num(),1,20))
