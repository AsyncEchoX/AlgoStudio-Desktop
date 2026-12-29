from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def findDiagonalOrder(self, nums: list[list[int]]) -> list[int]:  # @5
        ans = []  # @6
        queue = deque()  # @7
        if len(nums) > 0:  # @8
            queue.append([0, 0])  # @9
        while len(queue) > 0:  # @11
            cell = queue[0]  # @12
            queue.popleft()  # @13
            row = cell[0]  # @14
            col = cell[1]  # @15
            ans.append(nums[row][col])  # @16
            if col == 0 and row + 1 < len(nums):  # @17
                queue.append([row + 1, 0])  # @18
            if col + 1 < len(nums[row]):  # @20
                queue.append([row, col + 1])  # @21
        return ans  # @24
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
