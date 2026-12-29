class Solution:  # @4 把解法和辅助方法放在同一类中。
    def searchMatrix(self, a: list[list[int]], target: int) -> bool:  # @5
        m = len(a)  # @6
        n = 0 if m == 0 else len(a[0])  # @- 没有任何行时列数为 0，先检查行数再读取第一行。
        found = self.find(a, target, 0, m, 0, n)  # @7
        return found  # @8

    def find(self, a: list[list[int]], x: int, top: int, bottom: int, lo: int, hi: int) -> bool:  # @10
        if top >= bottom or lo >= hi:  # @11
            return False  # @12
        mid = lo + (hi - lo) // 2  # @14
        cut = top  # @15
        while cut < bottom and a[cut][mid] < x:  # @16
            cut += 1  # @17
        if cut < bottom and a[cut][mid] == x:  # @19
            return True  # @20
        upper = self.find(a, x, top, cut, mid + 1, hi)  # @22
        answer = upper or self.find(a, x, cut, bottom, lo, mid)  # @23
        return answer  # @24
# %%
def solve(data, s):
    a = data.grid()
    data.check(len(a) <= 16 and (len(a) == 0 or len(a[0]) <= 16), '矩阵最多 16 行、16 列')
    for i in range(len(a)):
        for j in range(len(a[i])):
            data.check((i == 0 or a[i - 1][j] <= a[i][j]) and (j == 0 or a[i][j - 1] <= a[i][j]), '矩阵每一行和每一列都必须非递减')
    return s.searchMatrix(a, data.num())
