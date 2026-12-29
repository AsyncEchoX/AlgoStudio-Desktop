class Solution:  # @4 封装解法，每次处理一组独立输入。
    def maxDistToClosest(self, seats: list[int]) -> int:  # @5
        n = len(seats)  # @6
        best = 0  # @7
        dist = [0] * (n)  # @8
        gap = n  # @9
        for i in range(0, n):  # @10
            gap = 0 if seats[i] == 1 else gap + 1  # @11
            dist[i] = gap  # @12
        gap = n  # @14
        for step in range(0, n):  # @15
            i = n - 1 - step  # @16
            gap = 0 if seats[i] == 1 else gap + 1  # @17
            if seats[i] == 0:  # @18
                near = min(dist[i], gap)  # @19
                best = max(best, near)  # @20
        return best  # @23
# %%
def solve(data, s):
    a=data.ints()
    data.check(len(a)>=2 and len(a)<=64,"数据尺寸无效。")
    for x in a: data.range(x,0,1)
    data.check(0<sum(a)<len(a),"至少需要一个空位和一名乘客。")
    return s.maxDistToClosest(a)
