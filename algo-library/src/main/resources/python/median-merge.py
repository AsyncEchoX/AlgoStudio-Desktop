class Solution:  # @4 把解法和辅助方法放在同一类中。
    def findMedianSortedArrays(self, a: list[int], b: list[int]) -> float:  # @5
        n = len(a) + len(b)  # @6
        i, j = 0, 0  # @7
        prev, cur = 0, 0  # @8
        for k in range(n // 2 + 1):  # @9
            prev = cur  # @10
            fromA = j == len(b) or (i < len(a) and a[i] <= b[j])  # @11
            cur = a[i] if fromA else b[j]  # @12
            if fromA:  # @- 判断 fromA，成立时执行下方缩进语句。
                i += 1  # @- 更新 i，供下一步使用。
            else:  # @- 前面的条件都不成立时，进入这个分支。
                j += 1  # @- 更新 j，供下一步使用。
        return float(cur if n % 2 == 1 else (prev + cur) / 2.0)  # @14
# %%
def solve(data, s):
    a = data.ints()
    b = data.ints()
    data.check(len(a) + len(b) > 0, '不能同时为空')
    for x in [a, b]:
        for i in range(1, len(x)):
            data.check(x[i - 1] <= x[i], '两个数组均需非递减')
    return s.findMedianSortedArrays(a, b)
