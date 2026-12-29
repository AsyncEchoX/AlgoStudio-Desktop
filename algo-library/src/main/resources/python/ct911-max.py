class Solution:  # @4 封装本题解法。
    def kidsWithCandies(self,a,extra):  # @5
        out = []  # @6
        best = a[0]  # @7
        for x in a:  # @8
            best = max(best,x)  # @9
        for x in a:  # @11
            ok = x+extra>=best  # @12
            out.append(ok)  # @13
        return out  # @15
# %%
def solve(data,s):
    a=data.ints()
    data.check(2<=len(a)<=24,"数量应为 2 至 24 项。")
    for x in a:
        data.range(x,1,100)
    return s.kidsWithCandies(a,data.range(data.num(),1,50))
