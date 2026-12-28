class Solution:  # @4 把解法和辅助方法放在同一类中。
    def searchMatrix(self, a: list[list[int]], target: int) -> bool:  # @5
        m = len(a)  # @6
        n = 0 if m == 0 else len(a[0])  # @- 没有任何行时列数为 0，先检查行数再读取第一行。
        for r in range(m):  # @7
            lo, hi = 0, n - 1  # @8
            while lo <= hi:  # @9
                mid = lo + (hi - lo) // 2  # @10
                if a[r][mid] < target:  # @11
                    lo = mid + 1  # @12
                elif a[r][mid] > target:  # @13
                    hi = mid - 1  # @14
                else:  # @15
                    return True  # @16
        return False  # @20
# %%
def solve(data, s):
    a = data.grid()
    data.check(len(a) <= 16 and (len(a) == 0 or len(a[0]) <= 16), '矩阵最多 16 行、16 列')
    for i in range(len(a)):
        for j in range(len(a[i])):
            data.check((i == 0 or a[i - 1][j] <= a[i][j]) and (j == 0 or a[i][j - 1] <= a[i][j]), '矩阵每一行和每一列都必须非递减')
    return s.searchMatrix(a, data.num())
