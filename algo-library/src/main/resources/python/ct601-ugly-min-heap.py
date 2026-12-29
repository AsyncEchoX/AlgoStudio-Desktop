import heapq  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def nthUglyNumber(self, n: int) -> int:  # @5
        heap = []  # @6
        seen = set()  # @7
        factors = [2, 3, 5]  # @8
        heapq.heappush(heap, 1)  # @9
        seen.add(1)  # @10
        for step in range(n - 1):  # @11
            value = heap[0]  # @12
            heapq.heappop(heap)  # @13
            for factor in factors:  # @14
                nxt = value * factor  # @15
                if nxt not in seen:  # @16
                    seen.add(nxt)  # @17
                    heapq.heappush(heap, nxt)  # @18
        return heap[0]  # @22
# %%
def solve(data, s):
    n = data.num()
    data.check(1 <= n and n <= 180, "n 取值为 1 至 180。")
    return s.nthUglyNumber(n)
