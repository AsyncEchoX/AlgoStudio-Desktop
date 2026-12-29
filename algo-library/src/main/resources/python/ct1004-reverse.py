class Solution:  # @4 封装解法，每次处理一组独立输入。
    def findWhetherExistsPath(self, n: int, graph: list[list[int]], start: int, target: int) -> bool:  # @5
        m = len(graph)  # @6
        ok = [0] * (n)  # @7
        ok[target] = 1  # @8
        for round in range(1, n):  # @9
            changed = False  # @10
            for e in range(0, m):  # @11
                a = graph[e][0]  # @12
                b = graph[e][1]  # @13
                if ok[a] == 0 and ok[b] == 1:  # @14
                    ok[a] = 1  # @15
                    changed = True  # @16
            if not changed:  # @19
                break  # @20
        return ok[start] == 1  # @23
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
