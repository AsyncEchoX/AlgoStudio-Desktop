class Solution:  # @4 把解法和辅助方法放在同一类中。
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:  # @5
        m = len(matrix)  # @6
        n = 0 if m == 0 else len(matrix[0])  # @- 把右侧计算结果保存到 n。
        r, c = 0, n - 1  # @7
        while r < m and c >= 0:  # @8
            x = matrix[r][c]  # @9
            if x == target:  # @10
                return True  # @11
            if x < target:  # @13
                r += 1  # @14
            else:  # @15
                c -= 1  # @16
        return False  # @19
# %%
def solve(data, s):
    a = data.grid()
    data.check(len(a) <= 16 and (len(a) == 0 or len(a[0]) <= 16), '矩阵最多 16 行、16 列')
    for i in range(len(a)):
        for j in range(len(a[i])):
            data.check((i == 0 or a[i - 1][j] <= a[i][j]) and (j == 0 or a[i][j - 1] <= a[i][j]), '矩阵每一行和每一列都必须非递减')
    return s.searchMatrix(a, data.num())
