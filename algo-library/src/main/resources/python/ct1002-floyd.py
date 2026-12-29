class Solution:  # @4 封装解法，每次处理一组独立输入。
    def checkIfPrerequisite(self, n: int, edges: list[list[int]], queries: list[list[int]]) -> list[bool]:  # @5
        m = len(edges)  # @6
        reach = [[0] * (n) for _ in range(n)]  # @7
        for e in range(0, m):  # @8
            a = edges[e][0]  # @9
            b = edges[e][1]  # @10
            reach[a][b] = 1  # @11
        for k in range(0, n):  # @13
            for i in range(0, n):  # @14
                if reach[i][k] == 1:  # @15
                    for j in range(0, n):  # @16
                        if reach[k][j] == 1:  # @17
                            reach[i][j] = 1  # @18
        out = []  # @24
        for pair in queries:  # @25
            source = pair[0]  # @26
            target = pair[1]  # @27
            out.append(reach[source][target] == 1)  # @28
        return out  # @30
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
