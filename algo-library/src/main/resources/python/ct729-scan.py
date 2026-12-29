class Solution:  # @4 封装本题解法。
    def distances(self,words,p,q):  # @5
        n = len(words)  # @6
        out = [0]*len(p)  # @7
        for i in range(len(p)):  # @8
            best = n  # @9
            x = y = -1  # @10
            for j in range(n):  # @11
                if words[j]==p[i]:  # @12
                    x = j  # @13
                if words[j]==q[i]:  # @15
                    y = j  # @16
                if x>=0 and y>=0:  # @18
                    best = min(best,abs(x-y))  # @19
            out[i] = best  # @22
        return out  # @24
# %%
def solve(data,s):
    w,p,q=data.words(),data.words(),data.words()
    data.check(1<=len(w)<=16 and 1<=len(p)==len(q)<=16,"词典与查询各 1 至 16 项，两列查询词等量。")
    for v in w+p+q:
        data.check(1<=len(v)<=7 and all("a"<=x<="z" for x in v),"每项为 1 至 7 个小写字母。")
    data.check(all(x in w and y in w and x!=y for x,y in zip(p,q)),"查询词须不同且在词典中。")
    return s.distances(w,p,q)
