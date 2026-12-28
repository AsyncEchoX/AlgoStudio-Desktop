class Solution:  # @4 把解法和辅助方法放在同一类中。
    def sortArray(self, a: list[int]) -> list[int]:  # @5
        buf = [0] * len(a)  # @6
        self.sort(a, buf, 0, len(a))  # @7
        return a  # @8

    def sort(self, a: list[int], buf: list[int], lo: int, hi: int) -> None:  # @11
        if hi - lo < 2:  # @12
            return  # @13
        mid = lo + (hi - lo) // 2  # @15
        self.sort(a, buf, lo, mid)  # @16
        self.sort(a, buf, mid, hi)  # @17
        i, j = lo, mid  # @18
        for k in range(lo, hi):  # @19
            left = j == hi or (i < mid and a[i] <= a[j])  # @20
            buf[k] = a[i] if left else a[j]  # @21
            if left:  # @- 判断 left，成立时执行下方缩进语句。
                i += 1  # @- 更新 i，供下一步使用。
            else:  # @- 前面的条件都不成立时，进入这个分支。
                j += 1  # @- 更新 j，供下一步使用。
        for k in range(lo, hi):  # @23
            a[k] = buf[k]  # @24
        return  # @26
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) <= 80, '演示最多 80 项')
    return s.sortArray(a)
