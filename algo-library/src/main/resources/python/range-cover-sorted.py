class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def smallestRange(self, nums: list[list[int]]) -> list[int]:  # @5
        total = 0  # @6
        for row in nums:  # @7
            total += len(row)  # @8
        items = [[0] * 2 for _ in range(total)]  # @10
        pos = 0  # @11
        for i in range(len(nums)):  # @12
            for value in nums[i]:  # @13
                items[pos][0] = value  # @14
                items[pos][1] = i  # @15
                pos += 1  # @16
        items.sort(key=lambda row: row[0])  # @19
        freq = [0] * (len(nums))  # @20
        covered = 0  # @21
        left = 0  # @22
        bestLeft = items[0][0]  # @23
        bestRight = items[total - 1][0]  # @24
        for right in range(total):  # @25
            group = items[right][1]  # @26
            if freq[group] == 0:  # @27
                covered += 1  # @28
            freq[group] += 1  # @30
            while covered == len(nums):  # @31
                low = items[left][0]  # @32
                high = items[right][0]  # @33
                if high - low < bestRight - bestLeft:  # @34
                    bestLeft = low  # @35
                    bestRight = high  # @36
                drop = items[left][1]  # @38
                freq[drop] -= 1  # @39
                if freq[drop] == 0:  # @40
                    covered -= 1  # @41
                left += 1  # @43
        return [bestLeft, bestRight]  # @46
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
