class Solution:  # @4 封装解法，每次处理一组独立输入。
    def minCostToSupplyWater(self, n: int, wells: list[int], pipes: list[list[int]]) -> int:  # @5
        total = 0  # @6
        link = [[0] * (n) for _ in range(n)]  # @7
        cost = wells.copy()  # @8
        used = [0] * (n)  # @9
        for i in range(0, n):  # @10
            for j in range(0, n):  # @11
                link[i][j] = 100001  # @12
        for p in pipes:  # @15
            x = p[0] - 1  # @16
            y = p[1] - 1  # @17
            link[x][y] = min(link[x][y],p[2])  # @18
            link[y][x] = link[x][y]  # @19
        for step in range(0, n):  # @21
            u = -1  # @22
            for i in range(0, n):  # @23
                if used[i] == 0 and (u < 0 or cost[i] < cost[u]):  # @24
                    u = i  # @25
            used[u] = 1  # @28
            total += cost[u]  # @29
            for v in range(0, n):  # @30
                if used[v] == 0:  # @31
                    cost[v] = min(cost[v],link[u][v])  # @32
        return total  # @36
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
