class Solution:  # @4 封装解法，每次处理一组独立输入。
    def maximalNetworkRank(self, n: int, roads: list[list[int]]) -> int:  # @5
        m = len(roads)  # @6
        mask = [0] * n  # @7
        for i in range(0, m):  # @8
            u = roads[i][0]  # @9
            v = roads[i][1]  # @10
            bit = 1 << i  # @11
            mask[u] |= bit  # @12
            mask[v] |= bit  # @13
        best = 0  # @15
        for i in range(0, n):  # @16
            for j in range(i + 1, n):  # @17
                both = mask[i] | mask[j]  # @18
                rank = both.bit_count()  # @19
                best = max(best, rank)  # @20
        return best  # @23
# %%
def solve(data, s):
    n=data.range(data.num(),2,16)
    a=data.grid()
    data.check(len(a)>=0 and len(a)<=40 and (len(a)==0 or len(a[0])==2),"数据尺寸无效。")
    for row in a:
        for x in row: data.range(x,0,n-1)
    data.check(all(i!=j for i,j in a) and len(set(tuple(sorted(p)) for p in a))==len(a),"自环或重复道路。")
    return s.maximalNetworkRank(n,a)
