class Solution:  # @4 封装解法，每次处理一组独立输入。
    def maximalNetworkRank(self, n: int, roads: list[list[int]]) -> int:  # @5
        m = len(roads)  # @6
        degree = [0] * (n)  # @7
        edge = [[0] * (n) for _ in range(n)]  # @8
        for i in range(0, m):  # @9
            u = roads[i][0]  # @10
            v = roads[i][1]  # @11
            degree[u] += 1  # @12
            degree[v] += 1  # @13
            edge[u][v] = 1  # @14
            edge[v][u] = 1  # @15
        best = 0  # @17
        for i in range(0, n):  # @18
            for j in range(i + 1, n):  # @19
                rank = degree[i] + degree[j] - edge[i][j]  # @20
                best = max(best, rank)  # @21
        return best  # @24
# %%
def solve(data, s):
    n=data.range(data.num(),2,16)
    a=data.grid()
    data.check(len(a)>=0 and len(a)<=40 and (len(a)==0 or len(a[0])==2),"数据尺寸无效。")
    for row in a:
        for x in row: data.range(x,0,n-1)
    data.check(all(i!=j for i,j in a) and len(set(tuple(sorted(p)) for p in a))==len(a),"自环或重复道路。")
    return s.maximalNetworkRank(n,a)
