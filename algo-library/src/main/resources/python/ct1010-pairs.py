class Solution:  # @4 封装本题解法。
    def countOdds(self,low,high):  # @5
        size=high-low+1  # @6
        total=size//2  # @7
        if size%2==1 and low%2==1:  # @8
            total+=1  # @9
        return total  # @11
# %%
def solve(data,s):
    low=data.range(data.num(),0,1000000000)
    return s.countOdds(low,data.range(data.num(),low,1000000000))
