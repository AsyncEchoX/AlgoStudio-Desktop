class Solution:  # @4 把解法和辅助方法放在同一类中。
    def rotate(self, a: list[list[int]]) -> None:  # @5
        n = len(a)  # @6
        for lo in range(n // 2):  # @7
            hi = n - 1 - lo  # @8
            for j in range(lo, hi):  # @9
                k = n - 1 - j  # @10
                top = a[lo][j]  # @11
                a[lo][j] = a[k][lo]  # @12
                a[k][lo] = a[hi][k]  # @13
                a[hi][k] = a[j][hi]  # @14
                a[j][hi] = top  # @15
        return  # @18
# %%
def solve(data, s):
    a = data.grid()
    data.check(len(a) <= 16 and (len(a) == 0 or len(a) == len(a[0])), '顺时针原地旋转需要不超过 16 阶的方阵')
    s.rotate(a)
    return a
