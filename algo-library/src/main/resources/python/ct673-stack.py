class Solution:  # @4 封装本题解法。
    def mostCompetitive(self,a,k):  # @5
        n = len(a)  # @6
        out = [0]*k  # @7
        size = 0  # @8
        for i in range(n):  # @9
            while size > 0 and out[size-1] > a[i] and size-1+n-i >= k:  # @10
                size -= 1  # @11
            if size < k:  # @13
                out[size] = a[i]  # @14
                size += 1  # @15
        return out  # @18
# %%
def solve(data,s):
    a=data.ints()
    data.check(1<=len(a)<=60,"需要 1 至 60 项。")
    for x in a:
        data.range(x,0,1000000000)
    return s.mostCompetitive(a,data.range(data.num(),1,len(a)))
