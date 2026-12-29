class Solution:  # @4 封装本题解法。
    def findMissingRanges(self,a,lo,hi):  # @5
        out = []  # @6
        start = lo  # @7
        for x in a:  # @8
            if start<x:  # @9
                out.append([start,x-1])  # @10
            start = x+1  # @12
        if start<=hi:  # @14
            out.append([start,hi])  # @15
        return out  # @17
# %%
def solve(data,s):
    a=data.ints()
    lo=data.range(data.num(),-1000000000,1000000000)
    hi=data.range(data.num(),lo,1000000000)
    data.check(len(a)<=40,"最多 40 项。")
    prev=lo-1
    for x in a:
        data.check(prev<x<=hi,"数组须严格递增且在范围内。")
        prev=x
    return s.findMissingRanges(a,lo,hi)
