class Solution:  # @4 封装本题解法。
    def simulate(self,ops):  # @5
        out = []  # @6
        next = []  # @7
        next.append([0]*26)  # @8
        end = set()  # @9
        for t in ops:  # @10
            w=t[1:]  # @11
            if t[0]=="+":  # @12
                u = 0  # @13
                for c in w:  # @14
                    k = ord(c)-97  # @15
                    if next[u][k]==0:  # @16
                        next[u][k]=len(next)  # @17
                        next.append([0]*26)  # @18
                    u=next[u][k]  # @20
                end.add(u)  # @22
            else:  # @23
                active=[0]  # @24
                for c in w:  # @25
                    layer=[]  # @26
                    lo = 0 if c=="." else ord(c)-97  # @27
                    hi = 26 if c=="." else lo+1  # @28
                    for u in active:  # @29
                        for k in range(lo,hi):  # @30
                            v=next[u][k]  # @31
                            if v!=0:  # @32
                                layer.append(v)  # @33
                    active=layer  # @37
                ok=False  # @39
                for u in active:  # @40
                    if u in end:  # @41
                        ok=True  # @42
                        break  # @43
                out.append(int(ok))  # @46
        return out  # @49
# %%
def solve(data,s):
    ops=data.words()
    data.check(len(ops)<=30,"最多 30 项。")
    for t in ops:
        data.check(2<=len(t)<=13 and t[0] in "+?" and all("a"<=c<="z" or t[0]=="?" and c=="." for c in t[1:]),"添加或查询格式有误。")
    return s.simulate(ops)
