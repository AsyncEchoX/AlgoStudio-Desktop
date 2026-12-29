class Solution:  # @4 封装解法，每次处理一组独立输入。
    def minCostConnectPoints(self, points: list[list[int]]) -> int:  # @5
        n = len(points)  # @6
        total = 0  # @7
        used = [0] * (n)  # @8
        cost = [0] * (n)  # @9
        for i in range(1, n):  # @10
            cost[i] = 4000001  # @11
        for step in range(0, n):  # @13
            u = -1  # @14
            for i in range(0, n):  # @15
                if used[i] == 0 and (u == -1 or cost[i] < cost[u]):  # @16
                    u = i  # @17
            used[u] = 1  # @20
            total += cost[u]  # @21
            for v in range(0, n):  # @22
                if used[v] == 0:  # @23
                    w = abs(points[u][0] - points[v][0]) + abs(points[u][1] - points[v][1])  # @24
                    cost[v] = min(cost[v], w)  # @25
        return total  # @29
# %%
def solve(data, s):
    a=data.grid()
    data.check(len(a)>=1 and len(a)<=12 and (len(a)==0 or len(a[0])==2),"数据尺寸无效。")
    for row in a:
        for x in row: data.range(x,-1000000,1000000)
    data.check(len(set(map(tuple,a)))==len(a),"点不能重复。")
    return s.minCostConnectPoints(a)
