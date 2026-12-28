class Solution:  # @4 把解法和辅助方法放在同一类中。
    def sortArray(self, a: list[int]) -> list[int]:  # @5
        self.quick(a, 0, len(a) - 1)  # @6
        return a  # @7

    def quick(self, a: list[int], l: int, r: int) -> None:  # @9
        if l >= r:  # @10
            return  # @11
        pivot, i, j = a[l], l, r  # @13
        while i < j:  # @14
            while i < j and a[j] >= pivot:  # @15
                j -= 1  # @- 更新 j，供下一步使用。
            a[i] = a[j]  # @16
            while i < j and a[i] <= pivot:  # @17
                i += 1  # @- 更新 i，供下一步使用。
            a[j] = a[i]  # @18
        a[i] = pivot  # @20
        self.quick(a, l, i - 1)  # @21
        self.quick(a, i + 1, r)  # @22
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) <= 96, '快速排序演示最多 96 项')
    return s.sortArray(a)
