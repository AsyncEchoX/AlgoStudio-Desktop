class Solution:  # @4 把解法和辅助方法放在同一类中。
    def nextPermutation(self, a: list[int]) -> None:  # @5
        i = len(a) - 2  # @6
        while i >= 0 and a[i] >= a[i + 1]:  # @7
            i -= 1  # @8
        if i >= 0:  # @10
            j = len(a) - 1  # @11
            while a[j] <= a[i]:  # @12
                j -= 1  # @- 更新 j，供下一步使用。
            tmp = a[i]  # @13
            a[i] = a[j]  # @14
            a[j] = tmp  # @15
        startAt = max(0, i + 1)  # @17
        a[startAt:len(a)] = sorted(a[startAt:len(a)])  # @18
        return  # @19
# %%
def solve(data, s):
    a = data.ints()
    s.nextPermutation(a)
    return a
