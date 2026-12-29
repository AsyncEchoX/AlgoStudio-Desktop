class Solution:  # @4 封装解法，每次处理一组独立输入。
    def findCheapestPrice(self, n: int, flights: list[list[int]], src: int, dst: int, k: int) -> int:  # @5
        limit = k + 1  # @6
        cost = [0] * n  # @7
        cost = [10000] * n  # @8
        cost[src] = 0  # @9
        for i in range(0, limit):  # @10
            next = cost.copy()  # @11
            for edge in flights:  # @12
                price = cost[edge[0]] + edge[2]  # @13
                next[edge[1]] = min(next[edge[1]], price)  # @14
            cost = next  # @16
        if cost[dst] < 10000:  # @18
            return cost[dst]  # @19
        return -1  # @21
# %%
def solve(data, s):
    n=data.range(data.num(),2,6)
    f=data.grid()
    data.check(len(f)>=0 and len(f)<=12 and (len(f)==0 or len(f[0])==3),"数据尺寸无效。")
    for row in f:
        for x in row: data.range(x,0,100)
    src=data.range(data.num(),0,5)
    t=data.range(data.num(),0,5)
    k=data.range(data.num(),0,5)
    data.check(src < n and t < n and src != t and k < n,"端点或中转数无效。")
    seen=set()
    for i,j,w in f:
        data.check(i<n and j<n and i!=j and w>0 and (i,j) not in seen,"航班无效。")
        seen.add((i,j))
    return s.findCheapestPrice(n,f,src,t,k)
