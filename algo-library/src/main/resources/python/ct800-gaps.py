class Solution:  # @4 封装本题解法。
    def findMaxConsecutiveOnes(self,a):  # @5
        best=0  # @6
        prev=-1  # @7
        n=len(a)  # @8
        for i in range(n+1):  # @9
            if i==n or a[i]==0:  # @10
                gap=i-prev-1  # @11
                best=max(best,gap)  # @12
                prev=i  # @13
        return best  # @16
# %%
def solve(data,s):
    a=data.ints()
    data.check(1<=len(a)<=80,"数量应为 1 至 80 项。")
    for x in a:
        data.range(x,0,1)
    return s.findMaxConsecutiveOnes(a)
