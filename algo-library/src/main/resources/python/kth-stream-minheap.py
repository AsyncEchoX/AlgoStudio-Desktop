import heapq  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def kthLargest(self, k: int, initial: list[int], stream: list[int]) -> list[int]:  # @5
        heap = []  # @6
        for value in initial:  # @7
            heapq.heappush(heap, value)  # @8
            if len(heap) > k:  # @9
                heapq.heappop(heap)  # @10
        result = []  # @13
        for value in stream:  # @14
            heapq.heappush(heap, value)  # @15
            if len(heap) > k:  # @16
                heapq.heappop(heap)  # @17
            result.append(heap[0])  # @19
        return result  # @21
# %%
def solve(data, s):
    k = data.num()
    initial = data.ints()
    stream = data.ints()
    data.check(0 <= len(initial) and len(initial) <= 24, "initial 长度应在 0 到 24 之间。")
    for item in initial:
        data.check(-2147483648 <= item and item <= 2147483647, "initial 每个值应在 -2147483648 至 2147483647 之间。")
    data.check(0 <= len(stream) and len(stream) <= 30, "stream 长度应在 0 到 30 之间。")
    for item in stream:
        data.check(-2147483648 <= item and item <= 2147483647, "stream 每个值应在 -2147483648 至 2147483647 之间。")
    data.check(1 <= k and k <= len(initial) + 1, "k 至少为 1，第一次新增后要能确定第 k 大。")
    return s.kthLargest(k, initial, stream)
