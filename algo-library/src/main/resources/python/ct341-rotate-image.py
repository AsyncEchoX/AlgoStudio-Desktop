class Solution:  # @4 把解法和辅助方法放在同一类中。
    def swap(self, a: list[list[int]], r1: int, c1: int, r2: int, c2: int) -> None:  # @5
        old = a[r1][c1]  # @6
        a[r1][c1] = a[r2][c2]  # @7
        a[r2][c2] = old  # @8

    def rotate(self, matrix: list[list[int]]) -> None:  # @11
        n = len(matrix)  # @12
        for i in range(n):  # @13
            for j in range(i + 1, n):  # @14
                self.swap(matrix, i, j, j, i)  # @15
        for i in range(n):  # @18
            left = 0  # @- 把右侧计算结果保存到 left。
            right = n - 1  # @- 把右侧计算结果保存到 right。
            while left < right:  # @19
                self.swap(matrix, i, left, i, right)  # @20
                left += 1  # @- 更新 left，供下一步使用。
                right -= 1  # @- 更新 right，供下一步使用。
        return  # @23
# %%
def solve(data, s):
    a = data.grid()
    data.check(len(a) <= 16 and (len(a) == 0 or len(a) == len(a[0])), '顺时针原地旋转需要不超过 16 阶的方阵')
    s.rotate(a)
    return a
