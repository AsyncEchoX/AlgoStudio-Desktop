class Solution:  # @4 把解法和辅助方法放在同一类中。
    def findMedianSortedArrays(self, a: list[int], b: list[int]) -> float:  # @5
        if len(a) > len(b):  # @6
            tmp = a  # @7
            a = b  # @8
            b = tmp  # @9
        m, n = len(a), len(b)  # @11
        half = (m + n + 1) // 2  # @12
        left, right = 0, m + 1  # @13
        while left < right:  # @14
            i = left + (right - left) // 2  # @15
            j = half - i  # @16
            if i < m and j > 0 and a[i] < b[j - 1]:  # @17
                left = i + 1  # @18
            else:  # @19
                right = i  # @20
        i = left  # @23
        j = half - i  # @- 把右侧计算结果保存到 j。
        aL = (-2**63) if i == 0 else a[i - 1]  # @24
        bL = (-2**63) if j == 0 else b[j - 1]  # @25
        low = max(aL, bL)  # @26
        if (m + n) % 2 == 1:  # @27
            return float(low)  # @28
        aR = (2**63 - 1) if i == m else a[i]  # @30
        bR = (2**63 - 1) if j == n else b[j]  # @31
        high = min(aR, bR)  # @32
        return (low + high) / 2.0  # @33 先求两个中间值的和，再用 / 计算可能带小数的中位数。
# %%
def solve(data, s):
    a = data.ints()
    b = data.ints()
    data.check(len(a) + len(b) > 0, '不能同时为空')
    for x in [a, b]:
        for i in range(1, len(x)):
            data.check(x[i - 1] <= x[i], '两个数组均需非递减')
    return s.findMedianSortedArrays(a, b)
