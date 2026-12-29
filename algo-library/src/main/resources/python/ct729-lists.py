class Solution:  # @4 封装本题解法。
    def distances(self,words,p,q):  # @5
        n = len(words)  # @6
        out = [0]*len(p)  # @7
        index = {}  # @8
        for i in range(n):  # @9
            index.setdefault(words[i],[]).append(i)  # @10
        for i in range(len(p)):  # @12
            best = n  # @13
            a,b = index[p[i]],index[q[i]]  # @14
            x = y = 0  # @15
            while x<len(a) and y<len(b):  # @16
                gap = a[x]-b[y]  # @17
                best = min(best,abs(gap))  # @18
                if gap<0:  # @19
                    x += 1  # @20
                else:  # @21
                    y += 1  # @22
            out[i] = best  # @25
        return out  # @27
# %%
def solve(data,s):
    w,p,q=data.words(),data.words(),data.words()
    data.check(1<=len(w)<=16 and 1<=len(p)==len(q)<=16,"词典与查询各 1 至 16 项，两列查询词等量。")
    for v in w+p+q:
        data.check(1<=len(v)<=7 and all("a"<=x<="z" for x in v),"每项为 1 至 7 个小写字母。")
    data.check(all(x in w and y in w and x!=y for x,y in zip(p,q)),"查询词须不同且在词典中。")
    return s.distances(w,p,q)
