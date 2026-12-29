class Solution:  # @4 封装解法，每次处理一组独立输入。
    def minCostConnectPoints(self, points: list[list[int]]) -> int:  # @5
        n = len(points)  # @6
        total = 0  # @7
        edges = []  # @8
        group = [0] * (n)  # @9
        for u in range(0, n):  # @10
            group[u] = u  # @11
            for v in range(u + 1, n):  # @12
                w = abs(points[u][0] - points[v][0]) + abs(points[u][1] - points[v][1])  # @13
                edges.append((w,u,v))  # @14
        edges.sort()  # @17
        for edge in edges:  # @18
            x = group[edge[1]]  # @19
            y = group[edge[2]]  # @20
            if x != y:  # @21
                total += edge[0]  # @22
                for i in range(0, n):  # @23
                    if group[i] == y:  # @24
                        group[i] = x  # @25
        return total  # @30
# %%
def solve(data, s):
    a=data.grid()
    data.check(len(a)>=1 and len(a)<=12 and (len(a)==0 or len(a[0])==2),"数据尺寸无效。")
    for row in a:
        for x in row: data.range(x,-1000000,1000000)
    data.check(len(set(map(tuple,a)))==len(a),"点不能重复。")
    return s.minCostConnectPoints(a)
