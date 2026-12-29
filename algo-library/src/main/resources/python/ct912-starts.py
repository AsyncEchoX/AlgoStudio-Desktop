class Solution:  # @4 封装本题解法。
    def simulate(self,a):  # @5
        n = len(a)  # @6
        out = [0]*n  # @7
        count = [0]*n  # @8
        best = 0  # @9
        for i in range(n):  # @10
            l = a[i][0]  # @11
            r = a[i][1]  # @12
            count[i] = 1  # @13
            for j in range(i):  # @14
                if l<=a[j][0]<r:  # @15
                    count[j] += 1  # @16
                    best = max(best,count[j])  # @17
                if a[j][0]<=l<a[j][1]:  # @19
                    count[i] += 1  # @20
            best = max(best,count[i])  # @23
            out[i] = best  # @24
        return out  # @26
# %%
def solve(data,s):
    a=data.grid()
    data.check(len(a)<=20,"最多 20 次预约。")
    for x in a:
        data.check(len(x)==2 and 0<=x[0]<x[1]<=1000000000,"预约需要递增的合法起止时间。")
    return s.simulate(a)
