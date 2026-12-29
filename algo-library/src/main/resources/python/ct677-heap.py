import heapq  # @- 按费用、航段数和城市选择下一项。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def findCheapestPrice(self, n: int, flights: list[list[int]], src: int, dst: int, k: int) -> int:  # @5
        limit = k + 1  # @6
        done = [[0] * (n) for _ in range(limit + 1)]  # @7
        heap = []  # @8
        heapq.heappush(heap,(0,0,src))  # @9
        while heap:  # @10
            top = heapq.heappop(heap)  # @11
            used = top[1]  # @12
            u = top[2]  # @13
            if u == dst:  # @14
                return top[0]  # @15
            if used < limit and done[used][u] == 0:  # @17
                done[used][u] = 1  # @18
                for edge in flights:  # @19
                    if edge[0] == u:  # @20
                        heapq.heappush(heap,(top[0]+edge[2],used+1,edge[1]))  # @21
        return -1  # @26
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
