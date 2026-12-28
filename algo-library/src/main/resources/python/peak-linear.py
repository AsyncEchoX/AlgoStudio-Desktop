class Solution:  # @4 把解法和辅助方法放在同一类中。
    def findPeakElement(self, a: list[int]) -> int:  # @5
        n = len(a)  # @6
        for i in range(1, n):  # @7
            if a[i - 1] > a[i]:  # @8
                return i - 1  # @9
        return n - 1  # @12
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) > 0, '数组不能为空')
    for i in range(1, len(a)):
        data.check(a[i] != a[i - 1], '相邻高度必须不同')
    return s.findPeakElement(a)
