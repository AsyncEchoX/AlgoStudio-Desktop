class Solution:  # @4 封装本题解法。
    def simulate(self,events):  # @5
        out = []  # @6
        saved = []  # @7
        for e in events:  # @8
            start,end = e  # @9
            l = 0  # @10
            r = len(saved)  # @11
            while l<r:  # @12
                m = (l+r)//2  # @13
                if saved[m][0]<start:  # @14
                    l = m+1  # @15
                else:  # @16
                    r = m  # @17
            left = l==0 or saved[l-1][1]<=start  # @20
            right = l==len(saved) or end<=saved[l][0]  # @21
            ok = left and right  # @22
            if ok:  # @23
                saved.insert(l,e)  # @24
            out.append(ok)  # @26
        return out  # @28
# %%
def solve(data,s):
    a=data.grid()
    data.check(len(a)<=20,"最多 20 次预约。")
    for x in a:
        data.check(len(x)==2 and 0<=x[0]<x[1]<=1000000000,"预约需要递增的合法起止时间。")
    return s.simulate(a)
