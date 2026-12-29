class Solution:  # @4 封装本题解法。
    def hasAlternatingBits(self,n):  # @5
        shifted = n>>1  # @6
        x = n^shifted  # @7
        common = x & (x+1)  # @8
        return common==0  # @9
# %%
def solve(data,s):
    return s.hasAlternatingBits(data.range(data.num(),1,2147483647))
