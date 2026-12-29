class Solution:  # @4 封装本题解法。
    def countOdds(self,low,high):  # @5
        through=(high+1)//2  # @6
        before=low//2  # @7
        return through-before  # @8
# %%
def solve(data,s):
    low=data.range(data.num(),0,1000000000)
    return s.countOdds(low,data.range(data.num(),low,1000000000))
