import heapq  # @- 对负重量使用最小堆来获得最大重量。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def lastStoneWeight(self, stones: list[int]) -> int:  # @5
        n = len(stones)  # @6
        heap = []  # @7
        for w in stones:  # @8
            heapq.heappush(heap, -w)  # @9
        while len(heap) > 1:  # @11
            x = -heapq.heappop(heap)  # @12
            y = -heapq.heappop(heap)  # @13
            if x > y:  # @14
                heapq.heappush(heap, y - x)  # @15
        if not heap:  # @18
            return 0  # @19
        return -heap[0]  # @21
# %%
def solve(data, s):
    a=data.ints()
    data.check(len(a)>=1 and len(a)<=30,"数据尺寸无效。")
    for x in a: data.range(x,1,1000)
    return s.lastStoneWeight(a)
