class Solution:  # @4 封装本题解法。
    def xorQueries(self,a,q):  # @5
        out = [0]*len(q)  # @6
        prefix = [0]*(len(a)+1)  # @7
        for i in range(len(a)):  # @8
            prefix[i+1] = prefix[i]^a[i]  # @9
        for i in range(len(q)):  # @11
            l,r = q[i]  # @12
            out[i] = prefix[r+1]^prefix[l]  # @13
        return out  # @15
# %%
def solve(data,s):
    a=data.ints()
    data.check(1<=len(a)<=40,"数量应为 1 至 40 项。")
    for x in a:
        data.range(x,1,1000000000)
    q=data.grid()
    data.check(1<=len(q)<=20,"查询数量为 1 至 20。")
    for e in q:
        data.check(len(e)==2 and 0<=e[0]<=e[1]<len(a),"区间必须有效且非空。")
    return s.xorQueries(a,q)
