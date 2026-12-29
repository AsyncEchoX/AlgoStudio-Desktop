class Solution:  # @4 封装本题解法。
    def simulate(self,a):  # @5
        n = len(a)  # @6
        out = [0]*n  # @7
        delta = {}  # @8
        for i in range(n):  # @9
            l = a[i][0]  # @10
            r = a[i][1]  # @11
            delta[l] = delta.get(l,0)+1  # @12
            delta[r] = delta.get(r,0)-1  # @13
            active,best = 0,0  # @14
            for x in sorted(delta):  # @15
                active += delta[x]  # @16
                best = max(best,active)  # @17
            out[i] = best  # @19
        return out  # @21
# %%
def solve(data,s):
    a=data.grid()
    data.check(len(a)<=20,"最多 20 次预约。")
    for x in a:
        data.check(len(x)==2 and 0<=x[0]<x[1]<=1000000000,"预约需要递增的合法起止时间。")
    return s.simulate(a)
