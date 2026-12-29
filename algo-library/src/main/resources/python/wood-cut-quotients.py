import heapq  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def woodCut(self, wood: list[int], k: int) -> int:  # @5
        heap = []  # @6
        for i in range(len(wood)):  # @7
            heapq.heappush(heap, [-wood[i], i, 1])  # @8
        length = 0  # @10
        for step in range(k):  # @11
            item = heap[0]  # @12
            heapq.heappop(heap)  # @13
            length = -item[0]  # @14
            if length == 0:  # @15
                return 0  # @16
            index = item[1]  # @18
            count = item[2] + 1  # @19
            heapq.heappush(heap, [-(wood[index] // count), index, count])  # @20
        return length  # @22
# %%
def solve(data, s):
    wood = data.ints()
    k = data.num()
    data.check(1 <= len(wood) and len(wood) <= 24, "wood 长度应在 1 到 24 之间。")
    for item in wood:
        data.check(1 <= item and item <= 1000000000, "wood 每个值应在 1 至 1000000000 之间。")
    data.check(1 <= k and k <= 100, "k 取值为 1 至 100。")
    return s.woodCut(wood, k)
