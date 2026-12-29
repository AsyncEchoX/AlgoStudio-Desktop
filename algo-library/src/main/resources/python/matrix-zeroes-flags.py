class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def setZeroes(self, matrix: list[list[int]]) -> None:  # @5
        if len(matrix) == 0:  # @6
            return  # @7
        rows = [False] * (len(matrix))  # @9
        cols = [False] * (len(matrix[0]))  # @10
        for i in range(len(matrix)):  # @11
            for j in range(len(matrix[i])):  # @12
                if matrix[i][j] == 0:  # @13
                    rows[i] = True  # @14
                    cols[j] = True  # @15
        for i in range(len(matrix)):  # @19
            for j in range(len(matrix[i])):  # @20
                if rows[i] or cols[j]:  # @21
                    matrix[i][j] = 0  # @22
        return  # @26
# %%
def solve(data, s):
    matrix = data.grid()
    data.check(0 <= len(matrix) and len(matrix) <= 16, "矩阵行数超出范围。")
    for rowCheck in matrix:
        data.check(1 <= len(rowCheck) and len(rowCheck) <= 16, "矩阵列数超出范围。")
        for cell in rowCheck:
            data.check(-2147483648 <= cell and cell <= 2147483647, "请检查矩阵中的值。")
    s.setZeroes(matrix)
    return matrix
