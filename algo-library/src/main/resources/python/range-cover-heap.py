import heapq  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def smallestRange(self, nums: list[list[int]]) -> list[int]:  # @5
        heap = []  # @6
        high = nums[0][0]  # @7
        for i in range(len(nums)):  # @8
            value = nums[i][0]  # @9
            high = max(high, value)  # @10
            heapq.heappush(heap, [value, i, 0])  # @11
        bestLeft = heap[0][0]  # @13
        bestRight = high  # @14
        while len(heap) > 0:  # @15
            item = heap[0]  # @16
            heapq.heappop(heap)  # @17
            low = item[0]  # @18
            if high - low < bestRight - bestLeft:  # @19
                bestLeft = low  # @20
                bestRight = high  # @21
            row = item[1]  # @23
            pos = item[2] + 1  # @24
            if pos == len(nums[row]):  # @25
                break  # @26
            nextValue = nums[row][pos]  # @28
            high = max(high, nextValue)  # @29
            heapq.heappush(heap, [nextValue, row, pos])  # @30
        return [bestLeft, bestRight]  # @32
# %%
def solve(data, s):
    rowText = data.line().strip()
    nums = [] if rowText == '[]' else [data.numbers(row) for row in rowText.replace('；', ';').split(';')]
    data.check(len(nums) <= 64 and all(1 <= len(row) <= 64 for row in nums), "每行应有 1 至 64 个整数，最多 64 行。")
    data.check(1 <= len(nums) and len(nums) <= 8, "请给出 1 至 8 条列表。")
    sizeIn = 0
    for rowIn in nums:
        sizeIn += len(rowIn)
        data.check(sizeIn <= 52, "总元素数不能超过 52。")
        for iIn in range(len(rowIn)):
            data.check(-100000000 <= rowIn[iIn] and rowIn[iIn] <= 100000000, "元素绝对值不超过一亿。")
            data.check(iIn == 0 or rowIn[iIn - 1] <= rowIn[iIn], "每条列表应非递减。")
    return s.smallestRange(nums)
