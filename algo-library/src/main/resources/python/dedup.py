class Solution:  # @4 把解法和辅助方法放在同一类中。
    def removeDuplicates(self, a: list[int]) -> int:  # @5
        k = 0  # @6
        for read in range(len(a)):  # @7
            if k == 0 or a[read] != a[k - 1]:  # @8
                a[k] = a[read]  # @9
                k += 1  # @- 更新 k，供下一步使用。
        return k  # @12
# %%
def solve(data, s):
    a = data.ints()
    for i in range(1, len(a)):
        data.check(a[i] >= a[i - 1], '输入必须非递减')
    k = s.removeDuplicates(a)
    return a[:k]
