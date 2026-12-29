from collections import deque  # @- 引入支持首尾常数时间操作的队列。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def findRedundantConnection(self, edges: list[list[int]]) -> list[int]:  # @5
        n = len(edges)  # @6
        degree = [0] * (n + 1)  # @7
        for p in edges:  # @8
            degree[p[0]] += 1  # @9
            degree[p[1]] += 1  # @10
        q = deque()  # @12
        for i in range(1, n + 1):  # @13
            if degree[i] == 1:  # @14
                q.append(i)  # @15
        while q:  # @18
            u = q.popleft()  # @19
            degree[u] = 0  # @20
            for p in edges:  # @21
                if p[0] == u or p[1] == u:  # @22
                    v = p[1] if p[0] == u else p[0]  # @23
                    if degree[v] > 0:  # @24
                        degree[v] -= 1  # @25
                        if degree[v] == 1:  # @26
                            q.append(v)  # @27
        for i in range(0, n):  # @33
            id = n - i - 1  # @34
            if degree[edges[id][0]] > 0 and degree[edges[id][1]] > 0:  # @35
                return edges[id]  # @36
        return []  # @39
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
