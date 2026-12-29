from collections import deque  # @- 队列保存尚未展开的完整前缀。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def allPathsSourceTarget(self, graph: list[list[int]]) -> list[list[int]]:  # @5
        n = len(graph)  # @6
        out = []  # @7
        q = deque()  # @8
        q.append([0])  # @9
        while q:  # @10
            path = q.popleft()  # @11
            u = path[-1]  # @12
            if u == n - 1:  # @13
                out.append(path.copy())  # @14
            else:  # @16
                for v in graph[u]:  # @17
                    child = path.copy()  # @18
                    child.append(v)  # @19
                    q.append(child)  # @20
        out.sort()  # @24
        return out  # @25
# %%
def solve(data, s):
    a=data.grid()
    n=len(a)
    data.check(2<=n<=6 and len(a[0])==n,"需要方阵。")
    g = [[j for j,x in enumerate(row) if data.range(x,0,1)] for row in a]
    d = [sum(row) for row in zip(*a)]
    for _ in range(n):
        data.check(0 in d, "图不能有环。")
        k = d.index(0)
        d[k] = -1
        for u in g[k]: d[u] -= 1
    return s.allPathsSourceTarget(g)
