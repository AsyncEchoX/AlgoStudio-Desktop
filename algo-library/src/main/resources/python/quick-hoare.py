class Solution:  # @4 把解法和辅助方法放在同一类中。
    def sortArray(self, a: list[int]) -> list[int]:  # @5
        self.quick(a, 0, len(a) - 1)  # @6
        return a  # @7

    def quick(self, a: list[int], l: int, r: int) -> None:  # @9
        if l >= r:  # @10
            return  # @11
        pivot = a[l + (r - l) // 2]  # @13
        i, j = l, r  # @14
        while i <= j:  # @15
            while a[i] < pivot:  # @16
                i += 1  # @- 更新 i，供下一步使用。
            while a[j] > pivot:  # @17
                j -= 1  # @- 更新 j，供下一步使用。
            if i <= j:  # @18
                temp = a[i]  # @19
                a[i] = a[j]  # @20
                a[j] = temp  # @21
                i += 1  # @22
                j -= 1  # @23
        self.quick(a, l, j)  # @26
        self.quick(a, i, r)  # @27
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) <= 96, '快速排序演示最多 96 项')
    return s.sortArray(a)
