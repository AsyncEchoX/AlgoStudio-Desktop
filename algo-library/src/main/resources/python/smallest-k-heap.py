import heapq  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def smallestK(self, nums: list[int], k: int) -> list[int]:  # @5
        if k == 0:  # @6
            return [0] * 0  # @7
        heap = []  # @9
        for x in nums:  # @10
            if len(heap) < k:  # @11
                heapq.heappush(heap, -x)  # @12
            else:  # @13
                if x < -heap[0]:  # @14
                    heapq.heappop(heap)  # @15
                    heapq.heappush(heap, -x)  # @16
        ans = [0] * k  # @20
        for i in range(k - 1, -1, -1):  # @21
            ans[i] = -heap[0]  # @22
            heapq.heappop(heap)  # @23
        return ans  # @25
# %%
def solve(data, s):
    nums = data.ints()
    k = data.num()
    data.check(0 <= len(nums) and len(nums) <= 48, "nums 长度应在 0 到 48 之间。")
    for item in nums:
        data.check(-10000 <= item and item <= 10000, "nums 每个值应在 -10000 至 10000 之间。")
    data.check(0 <= k and k <= len(nums), "k 应在 0 与数组长度之间。")
    return s.smallestK(nums, k)
