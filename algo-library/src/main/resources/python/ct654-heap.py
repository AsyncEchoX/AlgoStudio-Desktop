import heapq  # @- 对三元组整体取反，让最小堆先弹出原排序键最大的点。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:  # @5
        n = len(points)  # @6
        heap = []  # @7
        for p in points:  # @8
            d = p[0] * p[0] + p[1] * p[1]  # @9
            heapq.heappush(heap,(-d,-p[0],-p[1]))  # @10
            if len(heap) > k:  # @11
                heapq.heappop(heap)  # @12
        out = [[0] * (2) for _ in range(k)]  # @15
        for i in range(k - 1, -1, -1):  # @16
            key = [-x for x in heapq.heappop(heap)]  # @17
            out[i][0] = key[1]  # @18
            out[i][1] = key[2]  # @19
        return out  # @21
# %%
def solve(data, s):
    a=data.grid()
    data.check(1<=len(a)<=20 and len(a[0])==2,"坐标格式无效。")
    for p in a:
        for x in p: data.range(x,-100,100)
    return s.kClosest(a,data.range(data.num(),1,len(a)))
