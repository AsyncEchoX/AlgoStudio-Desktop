class Solution:  # @4 封装本题解法。
    def validateBinaryTreeNodes(self,n,left,right):  # @5
        degree=[0]*n  # @6
        parent=[0]*n  # @7
        size=[0]*n  # @8
        parts=n  # @9
        for i in range(n):  # @10
            parent[i]=i  # @11
            size[i]=1  # @12
        for u in range(n):  # @14
            children=[left[u],right[u]]  # @15
            for v in children:  # @16
                if v!=-1:  # @17
                    degree[v]+=1  # @18
                    if degree[v]>1:  # @19
                        return False  # @20
                    a=u  # @22
                    b=v  # @23
                    while parent[a]!=a:  # @24
                        a=parent[a]  # @25
                    while parent[b]!=b:  # @27
                        b=parent[b]  # @28
                    if a==b:  # @30
                        return False  # @31
                    if size[a]<size[b]:  # @33
                        tmp=a  # @34
                        a=b  # @35
                        b=tmp  # @36
                    parent[b]=a  # @38
                    size[a]+=size[b]  # @39
                    parts-=1  # @40
        return parts==1  # @44
# %%
def solve(data,s):
    left=data.ints()
    right=data.ints()
    n=len(left)
    data.check(1<=n<=40 and len(right)==n,"两行应等长且各有 1 至 40 项。")
    for x in left+right:
        data.range(x,-1,n-1)
    return s.validateBinaryTreeNodes(n,left,right)
