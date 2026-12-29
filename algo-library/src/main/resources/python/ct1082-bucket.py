class Solution:  # @4 封装本题解法。
    def groupThePeople(self,sizes):  # @5
        out=[]  # @6
        n=len(sizes)  # @7
        pending=[]  # @8
        for i in range(n+1):  # @9
            pending.append([])  # @10
        for i in range(n):  # @12
            k=sizes[i]  # @13
            pending[k].append(i)  # @14
            if len(pending[k])==k:  # @15
                out.append(pending[k])  # @16
                pending[k]=[]  # @17
        return out  # @20
# %%
def solve(data,s):
    a=data.ints()
    data.check(1<=len(a)<=40,"数量应为 1 至 40 项。")
    for x in a:
        data.range(x,1,40)
    data.check(all(a.count(x)%x==0 for x in a),"每种人数须能整组分配。")
    return s.groupThePeople(a)
