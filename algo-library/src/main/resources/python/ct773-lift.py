class Solution:  # @4 封装本题解法。
    def ancestors(self,parent,queries):  # @5
        out = [0]*len(queries)  # @6
        n = len(parent)  # @7
        levels = 1  # @8
        while (1<<levels)<=n:  # @9
            levels += 1  # @10
        up = [[0]*n for _ in range(levels)]  # @12
        up[0]=parent.copy()  # @13
        for b in range(1,levels):  # @14
            for v in range(n):  # @15
                mid = up[b-1][v]  # @16
                up[b][v] = -1 if mid<0 else up[b-1][mid]  # @17
        for i in range(len(queries)):  # @20
            u = queries[i][0]  # @21
            k = queries[i][1]  # @22
            b = 0  # @23
            while k>0 and u>=0:  # @24
                if k&1:  # @25
                    u = up[b][u]  # @26
                k >>= 1  # @28
                b += 1  # @29
            out[i] = u  # @31
        return out  # @33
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
