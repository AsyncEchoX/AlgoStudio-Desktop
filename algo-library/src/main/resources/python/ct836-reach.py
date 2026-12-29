class Solution:  # @4 封装本题解法。
    def minRefuelStops(self, target: int, startFuel: int, stations: list[list[int]]) -> int:  # @5
        n = len(stations)  # @6
        far = [0] * (n + 1)  # @7
        far = [-1] * (n + 1)  # @8
        far[0] = startFuel  # @9
        for i in range(0, n):  # @10
            for k in range(i, 0 - 1, -1):  # @11
                if far[k] >= stations[i][0]:  # @12
                    far[k + 1] = max(far[k + 1], far[k] + stations[i][1])  # @13
        for k in range(0, n + 1):  # @17
            if far[k] >= target:  # @18
                return k  # @19
        return -1  # @22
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
