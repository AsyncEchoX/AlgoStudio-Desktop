import heapq  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def kSmallestPairs(self, a: list[int], b: list[int], k: int) -> list[list[int]]:  # @5
        low = a[0] + b[0]  # @6
        high = a[len(a) - 1] + b[len(b) - 1]  # @7
        while low < high:  # @8
            mid = low + (high - low) // 2  # @9
            count = 0  # @10
            j = len(b) - 1  # @11
            for value in a:  # @12
                while j >= 0 and value + b[j] > mid:  # @13
                    j -= 1  # @14
                count += j + 1  # @16
            if count >= k:  # @18
                high = mid  # @19
            else:  # @20
                low = mid + 1  # @21
        heap = []  # @24
        for i in range(len(a)):  # @25
            for j in range(len(b)):  # @26
                total = a[i] + b[j]  # @27
                if total >= low:  # @28
                    break  # @29
                heapq.heappush(heap, [total, i, j])  # @31
        start = len(b)  # @34
        for i in range(len(a)):  # @35
            while start > 0 and a[i] + b[start - 1] >= low:  # @36
                start -= 1  # @37
            j = start  # @39
            while j < len(b) and len(heap) < k and a[i] + b[j] == low:  # @40
                heapq.heappush(heap, [low, i, j])  # @41
                j += 1  # @42
        result = []  # @45
        while len(heap) > 0:  # @46
            item = heap[0]  # @47
            heapq.heappop(heap)  # @48
            result.append([a[item[1]], b[item[2]]])  # @49
        return result  # @51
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
