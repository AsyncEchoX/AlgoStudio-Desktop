class Solution:  # @4 封装本题解法。
    def minRefuelStops(self, target: int, startFuel: int, stations: list[list[int]]) -> int:  # @5
        n = len(stations)  # @6
        reach = startFuel  # @7
        stops = 0  # @8
        i = 0  # @9
        import heapq; fuel = []  # @10 最小堆存负油量，取出时恢复正号。
        while reach < target:  # @11
            while i < n and stations[i][0] <= reach:  # @12
                heapq.heappush(fuel, -stations[i][1])  # @13
                i += 1  # @14
            if not fuel:  # @16
                return -1  # @17
            extra = -heapq.heappop(fuel)  # @19
            reach += extra  # @20
            stops += 1  # @21
        return stops  # @23
# %%
def solve(data, s):
    target=data.range(data.num(),1,1000000000)
    start=data.range(data.num(),0,1000000000)
    stations=data.grid()
    data.range(len(stations),0,48)
    last=0
    for row in stations:
        data.range(len(row),2,2)
        data.range(row[0],last+1,target-1)
        data.range(row[1],1,1000000000)
        last=row[0]
    return s.minRefuelStops(target,start,stations)
