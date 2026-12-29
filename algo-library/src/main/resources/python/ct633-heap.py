import heapq  # @- 用最小堆维护最大的若干次爬升。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def furthestBuilding(self, heights: list[int], bricks: int, ladders: int) -> int:  # @5
        n = len(heights)  # @6
        heap = []  # @7
        for i in range(0, n - 1):  # @8
            gap = heights[i + 1] - heights[i]  # @9
            if gap > 0:  # @10
                heapq.heappush(heap,gap)  # @11
                if len(heap) > ladders:  # @12
                    bricks -= heapq.heappop(heap)  # @13
                if bricks < 0:  # @15
                    return i  # @16
        return n - 1  # @20
# %%
def solve(data, s):
    a=data.ints()
    data.check(1<=len(a)<=18,"建筑数无效。")
    for x in a: data.range(x,1,100)
    b,k = data.range(data.num(),0,1000), data.range(data.num(),0,18)
    return s.furthestBuilding(a,b,k)
