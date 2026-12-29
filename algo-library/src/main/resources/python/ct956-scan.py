class Solution:  # @4 封装本题解法。
    def findMaxAverage(self,a,k):  # @5
        n = len(a)  # @6
        best = -float("inf")  # @7
        for l in range(n-k+1):  # @8
            total = 0  # @9
            for r in range(l,n):  # @10
                total += a[r]  # @11
                length = r-l+1  # @12
                if length>=k:  # @13
                    mean = total/length  # @14
                    best = max(best,mean)  # @15
        return best  # @19
# %%
def solve(data,s):
    a=data.ints()
    data.check(1<=len(a)<=24,"数量应为 1 至 24 项。")
    for x in a:
        data.range(x,-10000,10000)
    return s.findMaxAverage(a,data.range(data.num(),1,len(a)))
