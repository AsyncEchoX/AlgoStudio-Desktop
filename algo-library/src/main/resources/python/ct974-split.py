class Solution:  # @4 封装本题解法。
    def findMissingRanges(self,a,lo,hi):  # @5
        out = []  # @6
        count = self.visit(a,0,len(a),lo,hi,out)  # @7
        return out  # @8
    def visit(self,a,l,r,lo,hi,out):  # @10
        if lo>hi:  # @11
            return 0  # @12
        if l==r:  # @14
            out.append([lo,hi])  # @15
            return 1  # @16
        m = (l+r)//2  # @18
        left = self.visit(a,l,m,lo,a[m]-1,out)  # @19
        right = self.visit(a,m+1,r,a[m]+1,hi,out)  # @20
        return left+right  # @21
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
