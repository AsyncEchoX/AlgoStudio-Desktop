class Solution:  # @4 封装本题解法。
    def groupThePeople(self,sizes):  # @5
        out=[]  # @6
        n=len(sizes)  # @7
        ids=[]  # @8
        done=[]  # @9
        for i in range(n):  # @10
            ids.append(i)  # @11
            done.append([])  # @12
        ids.sort(key=lambda i:sizes[i])  # @14
        start=0  # @15
        while start<n:  # @16
            k=sizes[ids[start]]  # @17
            end=ids[start+k-1]  # @18
            for j in range(start,start+k):  # @19
                done[end].append(ids[j])  # @20
            start+=k  # @22
        for row in done:  # @24
            if row:  # @25
                out.append(row)  # @26
        return out  # @29
# %%
def solve(data,s):
    a=data.ints()
    data.check(1<=len(a)<=40,"数量应为 1 至 40 项。")
    for x in a:
        data.range(x,1,40)
    data.check(all(a.count(x)%x==0 for x in a),"每种人数须能整组分配。")
    return s.groupThePeople(a)
