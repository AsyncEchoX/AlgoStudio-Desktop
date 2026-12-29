import heapq  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def medianSlidingWindow(self, nums: list[int], k: int) -> list[float]:  # @5
        low = []  # @6
        high = []  # @7
        retiredLow = {}  # @8
        retiredHigh = {}  # @9
        small = 0  # @10
        large = 0  # @11
        result = [0.0] * (len(nums) - k + 1)  # @12
        for right in range(len(nums)):  # @13
            x = nums[right]  # @14
            if small == 0 or x <= -low[0]:  # @15
                heapq.heappush(low, -x)  # @16
                small += 1  # @17
            else:  # @18
                heapq.heappush(high, x)  # @19
                large += 1  # @20
            if right >= k:  # @22
                drop = nums[right - k]  # @23
                if drop <= -low[0]:  # @24
                    small -= 1  # @25
                    retiredLow[drop] = retiredLow.get(drop, 0) + 1  # @26
                else:  # @27
                    large -= 1  # @28
                    retiredHigh[drop] = retiredHigh.get(drop, 0) + 1  # @29
                self.pruneLow(low, retiredLow)  # @31
                self.pruneHigh(high, retiredHigh)  # @32
            if small > large + 1:  # @34
                heapq.heappush(high, -low[0])  # @35
                heapq.heappop(low)  # @36
                small -= 1  # @37
                large += 1  # @38
                self.pruneLow(low, retiredLow)  # @39
            if small < large:  # @41
                heapq.heappush(low, -high[0])  # @42
                heapq.heappop(high)  # @43
                small += 1  # @44
                large -= 1  # @45
                self.pruneHigh(high, retiredHigh)  # @46
            if len(low) + len(high) > 2 * k:  # @48
                freshLow = []  # @49
                freshHigh = []  # @50
                while len(low) > 0:  # @51
                    self.pruneLow(low, retiredLow)  # @52
                    if len(low) > 0:  # @53
                        heapq.heappush(freshLow, -(-low[0]))  # @54
                        heapq.heappop(low)  # @55
                while len(high) > 0:  # @58
                    self.pruneHigh(high, retiredHigh)  # @59
                    if len(high) > 0:  # @60
                        heapq.heappush(freshHigh, high[0])  # @61
                        heapq.heappop(high)  # @62
                low = freshLow  # @65
                high = freshHigh  # @66
            if right + 1 >= k:  # @68
                value = -low[0] if k % 2 == 1 else high[0]  # @69
                result[right - k + 1] = ((-low[0]) + value) / 2.0  # @70
        return result  # @73

    def pruneLow(self, heap: list[int], retire: dict[int, int]) -> None:  # @76
        while len(heap) > 0 and retire.get(-heap[0], 0) > 0:  # @77
            x = -heap[0]  # @78
            heapq.heappop(heap)  # @79
            retire[x] -= 1  # @80
            if retire[x] == 0:  # @81
                retire.pop(x, None)  # @82
        return  # @85

    def pruneHigh(self, heap: list[int], retire: dict[int, int]) -> None:  # @88
        while len(heap) > 0 and retire.get(heap[0], 0) > 0:  # @89
            x = heap[0]  # @90
            heapq.heappop(heap)  # @91
            retire[x] -= 1  # @92
            if retire[x] == 0:  # @93
                retire.pop(x, None)  # @94
        return  # @97
# %%
def solve(data, s):
    nums = data.ints()
    k = data.num()
    data.check(1 <= len(nums) and len(nums) <= 40, "nums 长度应在 1 到 40 之间。")
    for item in nums:
        data.check(-2147483648 <= item and item <= 2147483647, "nums 每个值应在 -2147483648 至 2147483647 之间。")
    data.check(1 <= k and k <= len(nums), "请给出 1 和数组长度之间的窗口宽度。")
    return [f"{x:.1f}" for x in s.medianSlidingWindow(nums, k)]
