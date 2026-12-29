import heapq  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def kthSmallestPrimeFraction(self, arr: list[int], k: int) -> list[int]:  # @5
        heap = []  # @6
        for j in range(1, len(arr)):  # @7
            key = 1000000000 // arr[j]  # @8
            heapq.heappush(heap, [key, 0, j])  # @9
        for step in range(k - 1):  # @11
            cur = heap[0]  # @12
            heapq.heappop(heap)  # @13
            i = cur[1] + 1  # @14
            j = cur[2]  # @15
            if i < j:  # @16
                key = arr[i] * 1000000000 // arr[j]  # @17
                heapq.heappush(heap, [key, i, j])  # @18
        answer = heap[0]  # @21
        return [arr[answer[1]], arr[answer[2]]]  # @22
# %%
def solve(data, s):
    arr = data.ints()
    k = data.num()
    data.check(2 <= len(arr) and len(arr) <= 14, "arr 长度应在 2 到 14 之间。")
    for item in arr:
        data.check(1 <= item and item <= 30000, "arr 每个值应在 1 至 30000 之间。")
    for z in range(1, len(arr)):
        data.check(arr[z - 1] < arr[z], "输入需要严格递增。")
    data.check(arr[0] == 1, "第一项应为 1。")
    for zIn in range(1, len(arr)):
        dIn = 2
        while dIn * dIn <= arr[zIn]:
            data.check(arr[zIn] % dIn != 0, "除首项外必须都是素数。")
            dIn += 1
    data.check(1 <= k and k <= len(arr) * (len(arr) - 1) // 2, "k 不得超过可构造的分数个数。")
    return s.kthSmallestPrimeFraction(arr, k)
