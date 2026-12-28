class Solution:  # @4 把解法和辅助方法放在同一类中。
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:  # @5
        ans = []  # @6
        top, bottom = 0, len(matrix)  # @7
        left, right = 0, 0 if bottom == 0 else len(matrix[0])  # @8
        while top < bottom and left < right:  # @9
            for j in range(left, right):  # @10
                ans.append(matrix[top][j])  # @11
            top += 1  # @13
            for i in range(top, bottom):  # @14
                ans.append(matrix[i][right - 1])  # @15
            right -= 1  # @17
            if top >= bottom or left >= right:  # @18
                break  # @- 结束当前循环，转到循环之后。
            for j in range(right - 1, left - 1, -1):  # @19
                ans.append(matrix[bottom - 1][j])  # @20
            bottom -= 1  # @22
            for i in range(bottom - 1, top - 1, -1):  # @23
                ans.append(matrix[i][left])  # @24
            left += 1  # @26
        return ans  # @28
# %%
def solve(data, s):
    a = data.grid()
    data.check(len(a) <= 16 and (len(a) == 0 or len(a[0]) <= 16), '矩阵最多 16 行、16 列')
    return s.spiralOrder(a)
