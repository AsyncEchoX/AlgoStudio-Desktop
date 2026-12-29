from heapq import heappop, heappush  # @- heappush 维护小根堆，heappop 取出当前最小项并恢复堆序。


class Solution:  # @4 把解法和辅助方法放在同一类中。
    class MedianFinder:  # @5
        def __init__(self):  # @- 初始化当前实例的独立状态。
            self.low = []  # @6
            self.high = []  # @7

        def addNum(self, num: int) -> None:  # @9
            if not self.low or num <= -self.low[0]:  # @10
                heappush(self.low, -num)  # @11
            else:  # @12
                heappush(self.high, num)  # @13
            if len(self.low) > len(self.high) + 1:  # @15
                heappush(self.high, -heappop(self.low))  # @16
            elif len(self.high) > len(self.low):  # @17
                heappush(self.low, -heappop(self.high))  # @18

        def findMedian(self) -> float:  # @22
            if len(self.low) > len(self.high):  # @23
                return float(-self.low[0])  # @24
            return (-self.low[0] + self.high[0]) / 2.0  # @26

    def medians(self, nums: list[int]) -> list[float]:  # @30
        finder = Solution.MedianFinder()  # @31
        ans = []  # @32
        for i in range(len(nums)):  # @33
            finder.addNum(nums[i])  # @34
            median = finder.findMedian()  # @35
            ans.append(median)  # @36
        return ans  # @38
# %%
def solve(data, s):
    return s.medians(data.ints())
