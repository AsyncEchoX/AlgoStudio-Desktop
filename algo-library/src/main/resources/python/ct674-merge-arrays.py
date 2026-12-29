class Solution:  # @4 把解法和辅助方法放在同一类中。
    def merge(self, a: list[int], m: int, b: list[int], n: int) -> None:  # @5
        i, j, k = m - 1, n - 1, m + n - 1  # @6
        while j >= 0:  # @7
            takeA = i >= 0 and a[i] > b[j]  # @8
            a[k] = a[i] if takeA else b[j]  # @9
            k -= 1  # @- 更新 k，供下一步使用。
            if takeA:  # @- 判断 takeA，成立时执行下方缩进语句。
                i -= 1  # @- 更新 i，供下一步使用。
            else:  # @- 前面的条件都不成立时，进入这个分支。
                j -= 1  # @- 更新 j，供下一步使用。
        return  # @11
# %%
def solve(data, s):
    a = data.ints()
    b = data.ints()
    for x in [a, b]:
        for i in range(1, len(x)):
            data.check(x[i - 1] <= x[i], '两组数据均应非递减')
    dest = a + [0] * len(b)
    s.merge(dest, len(a), b, len(b))
    return dest
