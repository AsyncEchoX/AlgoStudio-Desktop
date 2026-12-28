from heapq import heappop, heappush  # @- heappush 维护小根堆，heappop 取出当前最小项并恢复堆序。


class Solution:  # @4 把解法和辅助方法放在同一类中。
    def findKthLargest(self, nums: list[int], k: int) -> int:  # @5
        high = []  # @6
        for i in range(len(nums)):  # @7
            x = nums[i]  # @8
            if len(high) < k:  # @9
                heappush(high, x)  # @10
            elif x > high[0]:  # @11
                old = heappop(high)  # @12
                heappush(high, x)  # @13
        return high[0]  # @16
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) > 0, '第 k 大需要非空数组')
    k = data.range(data.num(), 1, len(a))
    return s.findKthLargest(a, k)
