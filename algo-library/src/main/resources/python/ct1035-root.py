from math import sqrt  # @- 对非负判别式开平方。


class Solution:  # @4 封装本题解法。
    def arrangeCoins(self,n):  # @5
        disc=8*n+1  # @6
        k=int((sqrt(disc)-1)/2)  # @7
        need=k*(k+1)//2  # @8
        if need>n:  # @9
            k-=1  # @10
        elif need+k+1<=n:  # @11
            k+=1  # @12
        return k  # @14
# %%
def solve(data,s):
    return s.arrangeCoins(data.range(data.num(),1,2147483647))
