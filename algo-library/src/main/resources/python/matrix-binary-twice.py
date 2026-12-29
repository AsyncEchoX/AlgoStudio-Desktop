class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:  # @5
        left = 0  # @6
        right = len(matrix)  # @7
        while left < right:  # @8
            mid = (left + right) // 2  # @9
            if matrix[mid][0] <= target:  # @10
                left = mid + 1  # @11
            else:  # @12
                right = mid  # @13
        if left == 0:  # @16
            return False  # @17
        row = left - 1  # @19
        left = 0  # @20
        right = len(matrix[row])  # @21
        while left < right:  # @22
            mid = (left + right) // 2  # @23
            if matrix[row][mid] < target:  # @24
                left = mid + 1  # @25
            else:  # @26
                right = mid  # @27
        return left < len(matrix[row]) and matrix[row][left] == target  # @30
# %%
def solve(data, s):
    matrix = data.grid()
    target = data.num()
    data.check(0 <= len(matrix) and len(matrix) <= 16, "矩阵行数超出范围。")
    for rowCheck in matrix:
        data.check(1 <= len(rowCheck) and len(rowCheck) <= 16, "矩阵列数超出范围。")
        for cell in rowCheck:
            data.check(-2147483648 <= cell and cell <= 2147483647, "请检查矩阵中的值。")
    return s.searchMatrix(matrix, target)
