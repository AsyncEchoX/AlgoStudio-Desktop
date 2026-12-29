class Solution:  # @4 封装本题解法。
    def findReplaceString(self,s,ix,src,dst):  # @5
        n = len(s)  # @6
        mark = [0]*n  # @7
        for i in range(len(ix)):  # @8
            pos = ix[i]  # @9
            if s.startswith(src[i],pos):  # @10
                mark[pos] = i+1  # @11
        p = 0  # @14
        out = []  # @15
        while p<n:  # @16
            k = mark[p]-1  # @17
            if k>=0:  # @18
                out.append(dst[k])  # @19
                p += len(src[k])  # @20
            else:  # @21
                out.append(s[p])  # @22
                p += 1  # @23
        return "".join(out)  # @26
# %%
def solve(data,s):
    a=data.line()
    ix=data.ints()
    src=data.words()
    dst=data.words()
    def valid(w,n):
        return 1<=len(w)<=n and all('a'<=c<='z' for c in w)
    data.check(valid(a,50) and len(ix)<=15 and len(ix)==len(src)==len(dst),"请检查原串与操作数量。")
    used=set()
    for at,x,y in zip(ix,src,dst):
        data.range(at,0,len(a)-1)
        data.check(valid(x,12) and valid(y,12),"每个词含 1 至 12 个小写字母。")
        if a.startswith(x,at):
            for k in range(at,at+len(x)):
                data.check(k not in used,"实际匹配的范围不得重叠。")
                used.add(k)
    return s.findReplaceString(a,ix,src,dst)
