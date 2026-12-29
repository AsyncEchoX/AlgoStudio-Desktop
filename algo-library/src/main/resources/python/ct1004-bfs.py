from collections import deque  # @- 引入支持首尾常数时间操作的队列。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def findWhetherExistsPath(self, n: int, graph: list[list[int]], start: int, target: int) -> bool:  # @5
        m = len(graph)  # @6
        adj = []  # @7
        for i in range(0, n):  # @8
            adj.append([])  # @9
        for p in graph:  # @11
            adj[p[0]].append(p[1])  # @12
        seen = [0] * (n)  # @14
        q = deque()  # @15
        seen[start] = 1  # @16
        q.append(start)  # @17
        while q:  # @18
            u = q.popleft()  # @19
            if u == target:  # @20
                return True  # @21
            for v in adj[u]:  # @23
                if seen[v] == 0:  # @24
                    seen[v] = 1  # @25
                    q.append(v)  # @26
        return False  # @30
# %%
def solve(data, s):
    n=data.range(data.num(),1,16)
    graph=data.grid()
    data.check(len(graph)>=0 and len(graph)<=36 and (len(graph)==0 or len(graph[0])==2),"数据尺寸无效。")
    for row in graph:
        for x in row: data.range(x,0,n-1)
    start=data.range(data.num(),0,n-1)
    target=data.range(data.num(),0,n-1)
    return s.findWhetherExistsPath(n,graph,start,target)
