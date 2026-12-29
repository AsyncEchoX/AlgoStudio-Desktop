from collections import deque  # @- 按层遍历使用队列。


class Solution:  # @4 封装本题解法。
    def validateBinaryTreeNodes(self,n,left,right):  # @5
        degree=[0]*n  # @6
        for u in range(n):  # @7
            children=[left[u],right[u]]  # @8
            for v in children:  # @9
                if v!=-1:  # @10
                    degree[v]+=1  # @11
                    if degree[v]>1:  # @12
                        return False  # @13
        root=-1  # @18
        for i in range(n):  # @19
            if degree[i]==0:  # @20
                if root!=-1:  # @21
                    return False  # @22
                root=i  # @24
        if root==-1:  # @27
            return False  # @28
        q=deque()  # @30
        q.append(root)  # @31
        count=0  # @32
        while q:  # @33
            u=q.popleft()  # @34
            count+=1  # @35
            if left[u]!=-1:  # @36
                q.append(left[u])  # @37
            if right[u]!=-1:  # @39
                q.append(right[u])  # @40
        return count==n  # @43
# %%
def solve(data,s):
    left=data.ints()
    right=data.ints()
    n=len(left)
    data.check(1<=n<=40 and len(right)==n,"两行应等长且各有 1 至 40 项。")
    for x in left+right:
        data.range(x,-1,n-1)
    return s.validateBinaryTreeNodes(n,left,right)
