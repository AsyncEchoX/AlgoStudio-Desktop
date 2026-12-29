class Solution:  # @4 封装本题解法。
    def simulate(self,events):  # @5
        out = []  # @6
        saved = []  # @7
        for e in events:  # @8
            start,end = e  # @9
            ok = True  # @10
            for old in saved:  # @11
                if start<old[1] and old[0]<end:  # @12
                    ok = False  # @13
                    break  # @14
            if ok:  # @17
                saved.append(e)  # @18
            out.append(ok)  # @20
        return out  # @22
# %%
def solve(data,s):
    a=data.grid()
    data.check(len(a)<=20,"最多 20 次预约。")
    for x in a:
        data.check(len(x)==2 and 0<=x[0]<x[1]<=1000000000,"预约需要递增的合法起止时间。")
    return s.simulate(a)
