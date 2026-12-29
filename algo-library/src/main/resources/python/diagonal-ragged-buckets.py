class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def findDiagonalOrder(self, nums: list[list[int]]) -> list[int]:  # @5
        buckets = []  # @6
        for i in range(len(nums)):  # @7
            for j in range(len(nums[i])):  # @8
                key = i + j  # @9
                if key == len(buckets):  # @10
                    buckets.append([])  # @11
                buckets[key].append(nums[i][j])  # @13
        result = []  # @16
        for group in buckets:  # @17
            for p in range(len(group) - 1, -1, -1):  # @18
                result.append(group[p])  # @19
        return result  # @22
# %%
def solve(data, s):
    rowText = data.line().strip()
    nums = [] if rowText == '[]' else [data.numbers(row) for row in rowText.replace('；', ';').split(';')]
    data.check(len(nums) <= 64 and all(1 <= len(row) <= 64 for row in nums), "每行应有 1 至 64 个整数，最多 64 行。")
    data.check(0 <= len(nums) and len(nums) <= 10, "矩阵行数超出范围。")
    for rowCheck in nums:
        data.check(1 <= len(rowCheck) and len(rowCheck) <= 10, "矩阵列数超出范围。")
        for cell in rowCheck:
            data.check(-10000 <= cell and cell <= 10000, "请检查矩阵中的值。")
    return s.findDiagonalOrder(nums)
