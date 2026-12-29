class Solution:  # @4 封装本题解法。
    def findMaxConsecutiveOnes(self,a):  # @5
        best=0  # @6
        size=0  # @7
        for x in a:  # @8
            size=size+1 if x==1 else 0  # @9
            best=max(best,size)  # @10
        return best  # @12
# %%
def solve(data,s):
    a=data.ints()
    data.check(1<=len(a)<=80,"数量应为 1 至 80 项。")
    for x in a:
        data.range(x,0,1)
    return s.findMaxConsecutiveOnes(a)
