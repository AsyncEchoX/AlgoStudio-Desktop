class Solution:  # @4 封装本题解法。
    def ancestors(self,parent,queries):  # @5
        out = [0]*len(queries)  # @6
        for i in range(len(queries)):  # @7
            u = queries[i][0]  # @8
            k = queries[i][1]  # @9
            while k>0 and u>=0:  # @10
                u = parent[u]  # @11
                k -= 1  # @12
            out[i] = u  # @14
        return out  # @16
# %%
def solve(data,s):
    a=data.ints()
    n=len(a)
    data.check(1<=n<=40 and a[0]==-1,"根的父编号应为 -1，长度 1 至 40。")
    for x in a[1:]:
        data.range(x,0,n-1)
    for i in range(1,n):
        u=i
        for _ in range(n):
            if u==-1:
                break
            u=a[u]
        data.check(u==-1,"父指针存在环。")
    q=data.grid()
    data.check(1<=len(q)<=20,"需要 1 至 20 组查询。")
    for item in q:
        data.check(len(item)==2 and 0<=item[0]<n and 1<=item[1]<=n,"需要有效节点与步数。")
    return s.ancestors(a,q)
