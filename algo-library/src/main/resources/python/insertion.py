class Solution:  # @4 把解法和辅助方法放在同一类中。
    def sortArray(self, a: list[int]) -> list[int]:  # @5
        for i in range(1, len(a)):  # @6
            key, j = a[i], i  # @7
            while j > 0 and a[j - 1] > key:  # @8
                a[j] = a[j - 1]  # @9
                j -= 1  # @10
            a[j] = key  # @12
        return a  # @14
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) <= 80, '演示最多 80 项')
    return s.sortArray(a)
