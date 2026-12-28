class Solution:  # @4 把解法和辅助方法放在同一类中。
    def rotate(self, a: list[int], k: int) -> None:  # @5
        n = len(a)  # @6
        if n == 0:  # @7
            return  # @8
        k %= n  # @10
        if k == 0:  # @11
            return  # @12
        self.reverse(a, 0, n - 1)  # @14
        self.reverse(a, 0, k - 1)  # @15
        self.reverse(a, k, n - 1)  # @16
        return  # @17

    def reverse(self, a: list[int], l: int, r: int) -> None:  # @20
        while l < r:  # @21
            x = a[l]  # @22
            a[l] = a[r]  # @23
            a[r] = x  # @24
            l += 1  # @25
            r -= 1  # @26
        return  # @28
# %%
def solve(data, s):
    a = data.ints()
    k = data.num()
    data.check(k >= 0, '轮转次数应为非负整数')
    s.rotate(a, k)
    return a
