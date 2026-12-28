class Solution:  # @4 把解法和辅助方法放在同一类中。
    def setZeroes(self, matrix: list[list[int]]) -> None:  # @5
        if len(matrix) == 0 or len(matrix[0]) == 0:  # @6
            return  # @7
        m, n = len(matrix), len(matrix[0])  # @9
        rowZero, colZero = False, False  # @10
        for j in range(n):  # @11
            rowZero |= matrix[0][j] == 0  # @12
        for i in range(m):  # @14
            colZero |= matrix[i][0] == 0  # @15
        for i in range(1, m):  # @17
            for j in range(1, n):  # @18
                if matrix[i][j] == 0:  # @19
                    matrix[i][0] = 0  # @20
                    matrix[0][j] = 0  # @21
        for i in range(1, m):  # @25
            for j in range(1, n):  # @26
                if matrix[i][0] == 0 or matrix[0][j] == 0:  # @27
                    matrix[i][j] = 0  # @28
        if rowZero:  # @32
            matrix[0][:] = [0] * len(matrix[0])  # @33
        if colZero:  # @35
            for i in range(m):  # @36
                matrix[i][0] = 0  # @37
        return  # @40
# %%
def solve(data, s):
    a = data.grid()
    data.check(len(a) <= 16 and (len(a) == 0 or len(a[0]) <= 16), '矩阵最多 16 行、16 列')
    s.setZeroes(a)
    return a
