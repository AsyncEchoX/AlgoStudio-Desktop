from collections import deque  # @- 引入支持首尾常数时间操作的队列。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def checkIfPrerequisite(self, n: int, edges: list[list[int]], queries: list[list[int]]) -> list[bool]:  # @5
        m = len(edges)  # @6
        adj = []  # @7
        for i in range(0, n):  # @8
            adj.append([])  # @9
        for p in edges:  # @11
            adj[p[0]].append(p[1])  # @12
        out = []  # @14
        for pair in queries:  # @15
            source = pair[0]  # @16
            target = pair[1]  # @17
            seen = [0] * (n)  # @18
            q = deque()  # @19
            q.append(source)  # @20
            while q:  # @21
                u = q.popleft()  # @22
                for v in adj[u]:  # @23
                    if seen[v] == 0:  # @24
                        seen[v] = 1  # @25
                        q.append(v)  # @26
            out.append(seen[target] == 1)  # @30
        return out  # @32
# %%
def solve(data, s):
    n=data.range(data.num(),2,10)
    edges=data.grid()
    data.check(len(edges)>=0 and len(edges)<=24 and (len(edges)==0 or len(edges[0])==2),"数据尺寸无效。")
    for row in edges:
        for x in row: data.range(x,0,n-1)
    queries=data.grid()
    data.check(len(queries)>=0 and len(queries)<=12 and (len(queries)==0 or len(queries[0])==2),"数据尺寸无效。")
    for row in queries:
        for x in row: data.range(x,0,n-1)
    return s.checkIfPrerequisite(n,edges,queries)
