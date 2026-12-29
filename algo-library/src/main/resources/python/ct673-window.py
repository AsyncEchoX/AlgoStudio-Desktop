class Solution:  # @4 封装本题解法。
    def mostCompetitive(self,a,k):  # @5
        n = len(a)  # @6
        out = [0]*k  # @7
        start = 0  # @8
        for p in range(k):  # @9
            end = n-k+p  # @10
            best = start  # @11
            for i in range(start+1,end+1):  # @12
                if a[i] < a[best]:  # @13
                    best = i  # @14
            out[p] = a[best]  # @17
            start = best+1  # @18
        return out  # @20
# %%
def solve(data,s):
    a=data.ints()
    data.check(1<=len(a)<=60,"需要 1 至 60 项。")
    for x in a:
        data.range(x,0,1000000000)
    return s.mostCompetitive(a,data.range(data.num(),1,len(a)))
