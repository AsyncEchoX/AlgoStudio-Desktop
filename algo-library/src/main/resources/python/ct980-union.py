class Solution:  # @4 封装解法，每次处理一组独立输入。
    def findRedundantConnection(self, edges: list[list[int]]) -> list[int]:  # @5
        n = len(edges)  # @6
        parent = [0] * (n + 1)  # @7
        for i in range(1, n + 1):  # @8
            parent[i] = i  # @9
        for p in edges:  # @11
            a = p[0]  # @12
            while parent[a] != a:  # @13
                a = parent[a]  # @14
            b = p[1]  # @16
            while parent[b] != b:  # @17
                b = parent[b]  # @18
            if a == b:  # @20
                return p  # @21
            parent[a] = b  # @23
        return []  # @25
# %%
def solve(data, s):
    a=data.grid()
    data.check(len(a)>=3 and len(a)<=12 and (len(a)==0 or len(a[0])==2),"数据尺寸无效。")
    for row in a:
        for x in row: data.range(x,1,12)
    n=len(a);keys=set();vis={1}
    for u,v in a:
        x,y=sorted((u,v))
        data.check(y<=n and x<y and (x,y) not in keys,"边无效。")
        keys.add((x,y))
    for i in range(n):
        for x,y in a:
            if x in vis or y in vis:vis.update([x,y])
    data.check(len(vis)==n,"图不连通。")
    return s.findRedundantConnection(a)
