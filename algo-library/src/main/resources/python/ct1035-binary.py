class Solution:  # @4 封装本题解法。
    def arrangeCoins(self,n):  # @5
        lo=0  # @6
        hi=n+1  # @7
        while hi-lo>1:  # @8
            mid=(lo+hi)//2  # @9
            need=mid*(mid+1)//2  # @10
            if need<=n:  # @11
                lo=mid  # @12
            else:  # @13
                hi=mid  # @14
        return lo  # @17
# %%
def solve(data,s):
    return s.arrangeCoins(data.range(data.num(),1,2147483647))
