class Solution:  # @4 封装本题解法。
    def distributeCandies(self,candies,people):  # @5
        out = [0]*people  # @6
        lo,hi = 0,candies  # @7
        while lo<hi:  # @8
            m = lo+(hi-lo+1)//2  # @9
            cost = m*(m+1)//2  # @10
            if cost<=candies:  # @11
                lo = m  # @12
            else:  # @13
                hi = m-1  # @14
        for i in range(people):  # @17
            count = (lo+people-1-i)//people  # @18
            out[i] = count*(2*i+2+(count-1)*people)//2  # @19
        rest = candies-lo*(lo+1)//2  # @21
        out[lo%people] += rest  # @22
        return out  # @23
# %%
def solve(data,s):
    return s.distributeCandies(data.range(data.num(),1,500),data.range(data.num(),1,20))
