class Solution:  # @4 封装解法，每次处理一组独立输入。
    def minCostToSupplyWater(self, n: int, wells: list[int], pipes: list[list[int]]) -> int:  # @5
        total = 0  # @6
        edges = []  # @7
        parent = [0] * (n + 1)  # @8
        size = [0] * (n + 1)  # @9
        for i in range(0, n + 1):  # @10
            parent[i] = i  # @11
            size[i] = 1  # @12
            if i > 0:  # @13
                edges.append((wells[i-1],0,i))  # @14
        for p in pipes:  # @17
            edges.append((p[2],p[0],p[1]))  # @18
        edges.sort()  # @20
        for e in edges:  # @21
            u = e[1]  # @22
            v = e[2]  # @23
            while u != parent[u]:  # @24
                u = parent[u]  # @25
            while v != parent[v]:  # @27
                v = parent[v]  # @28
            if u != v:  # @30
                if size[u] < size[v]:  # @31
                    tmp = u  # @32
                    u = v  # @33
                    v = tmp  # @34
                parent[v] = u  # @36
                size[u] += size[v]  # @37
                total += e[0]  # @38
        return total  # @41
# %%
def solve(data, s):
    n=data.range(data.num(),1,12)
    wells=data.ints()
    data.check(len(wells)>=1 and len(wells)<=12,"数据尺寸无效。")
    for x in wells: data.range(x,0,100000)
    pipes=data.grid()
    data.check(len(pipes)>=0 and len(pipes)<=32 and (len(pipes)==0 or len(pipes[0])==3),"数据尺寸无效。")
    for row in pipes:
        for x in row: data.range(x,0,100000)
    data.check(len(wells) == n,"井数应与户数一致。")
    data.check(all(1<=x<=n and 1<=y<=n and x!=y for x,y,w in pipes),"管道端点无效。")
    return s.minCostToSupplyWater(n,wells,pipes)
