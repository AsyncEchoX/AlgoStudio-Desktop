class Solution:  # @4 把解法和辅助方法放在同一类中。
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:  # @5
        n = 0 if len(matrix) == 0 else len(matrix[0])  # @6
        total = len(matrix) * n  # @7
        left, right = 0, total  # @8
        while left < right:  # @9
            mid = left + (right - left) // 2  # @10
            r, c = mid // n, mid % n  # @11
            if matrix[r][c] < target:  # @12
                left = mid + 1  # @13
            else:  # @14
                right = mid  # @15
        return left < total and matrix[left // n][left % n] == target  # @18
# %%
def solve(data, s):
    a = data.grid()
    data.check(len(a) <= 16 and (len(a) == 0 or (len(a[0]) <= 16 and len(a) * len(a[0]) <= 128)), '演示上限为 16 行、16 列，格子总数最多 128')
    for i in range(len(a)):
        for j in range(1, len(a[i])):
            data.check(a[i][j - 1] <= a[i][j], '同一行必须非递减')
        if i > 0:
            data.check(a[i][0] > a[i - 1][len(a[i - 1]) - 1], '下一行首项必须大于上一行末项')
    return s.searchMatrix(a, data.num())
