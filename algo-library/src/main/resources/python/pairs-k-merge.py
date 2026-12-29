import heapq  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def kSmallestPairs(self, a: list[int], b: list[int], k: int) -> list[list[int]]:  # @5
        rows = len(a) <= len(b)  # @6
        size = min(k, min(len(a), len(b)))  # @7
        heap = []  # @8
        for p in range(size):  # @9
            i = p if rows else 0  # @10
            j = 0 if rows else p  # @11
            heapq.heappush(heap, [a[i] + b[j], i, j])  # @12
        result = []  # @14
        while len(result) < k:  # @15
            item = heap[0]  # @16
            heapq.heappop(heap)  # @17
            i = item[1]  # @18
            j = item[2]  # @19
            result.append([a[i], b[j]])  # @20
            if rows:  # @21
                j += 1  # @22
            else:  # @23
                i += 1  # @24
            if i < len(a) and j < len(b):  # @26
                heapq.heappush(heap, [a[i] + b[j], i, j])  # @27
        return result  # @30
# %%
def solve(data, s):
    a = data.ints()
    b = data.ints()
    k = data.num()
    data.check(1 <= len(a) and len(a) <= 14, "a 长度应在 1 到 14 之间。")
    for item in a:
        data.check(-100000000 <= item and item <= 100000000, "a 每个值应在 -100000000 至 100000000 之间。")
    for z in range(1, len(a)):
        data.check(a[z - 1] <= a[z], "输入需要非递减。")
    data.check(1 <= len(b) and len(b) <= 14, "b 长度应在 1 到 14 之间。")
    for item in b:
        data.check(-100000000 <= item and item <= 100000000, "b 每个值应在 -100000000 至 100000000 之间。")
    for z in range(1, len(b)):
        data.check(b[z - 1] <= b[z], "输入需要非递减。")
    data.check((1 <= k and k <= len(a) * len(b)) and k <= 50, "k 应在 1 至 50 之间且不超过组合总数。")
    return s.kSmallestPairs(a, b, k)
