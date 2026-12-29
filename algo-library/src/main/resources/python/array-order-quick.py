class Solution:  # @4 把解法和辅助方法放在同一类中。
    def sortArray(self, a: list[int]) -> list[int]:  # @5
        self.sort(a, 0, len(a))  # @6
        return a  # @7

    def sort(self, a: list[int], lo: int, hi: int) -> None:  # @10
        if hi - lo < 2:  # @11
            return  # @12
        pivot = a[lo + (hi - lo) // 2]  # @14
        lt, i, gt = lo, lo, hi  # @15
        while i < gt:  # @16
            if a[i] < pivot:  # @17
                self.swap(a, lt, i)  # @18
                lt += 1  # @19
                i += 1  # @20
            elif a[i] > pivot:  # @21
                gt -= 1  # @22
                self.swap(a, i, gt)  # @23
            else:  # @24
                i += 1  # @25
        self.sort(a, lo, lt)  # @28
        self.sort(a, gt, hi)  # @29
        return  # @30

    def swap(self, a: list[int], i: int, j: int) -> None:  # @33
        tmp = a[i]  # @34
        a[i] = a[j]  # @35
        a[j] = tmp  # @36
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) <= 96, '快速排序演示最多 96 项')
    return s.sortArray(a)
