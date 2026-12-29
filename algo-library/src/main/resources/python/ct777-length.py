class Solution:  # @4 封装本题解法。
    def simulate(self,ops):  # @5
        out = []  # @6
        groups = {}  # @7
        for t in ops:  # @8
            w=t[1:]  # @9
            if t[0]=="+":  # @10
                groups.setdefault(len(w),[]).append(w)  # @11
            else:  # @12
                ok=False  # @13
                for word in groups.get(len(w),[]):  # @14
                    j=0  # @15
                    while j<len(w) and (w[j]=="." or w[j]==word[j]):  # @16
                        j+=1  # @17
                    if j==len(w):  # @19
                        ok=True  # @20
                        break  # @21
                out.append(int(ok))  # @24
        return out  # @27
# %%
def solve(data,s):
    ops=data.words()
    data.check(len(ops)<=30,"最多 30 项。")
    for t in ops:
        data.check(2<=len(t)<=13 and t[0] in "+?" and all("a"<=c<="z" or t[0]=="?" and c=="." for c in t[1:]),"添加或查询格式有误。")
    return s.simulate(ops)
