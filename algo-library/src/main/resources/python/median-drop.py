class Solution:  # @4 把解法和辅助方法放在同一类中。
    def findMedianSortedArrays(self, a: list[int], b: list[int]) -> float:  # @5
        n = len(a) + len(b)  # @6
        low = self.kth(a, b, (n + 1) // 2)  # @7
        high = low if n % 2 == 1 else self.kth(a, b, n // 2 + 1)  # @8
        return (low + high) / 2.0  # @9

    def kth(self, a: list[int], b: list[int], k: int) -> int:  # @11
        i, j = 0, 0  # @12
        while i < len(a) and j < len(b) and k > 1:  # @13
            x = min(len(a) - 1, i + k // 2 - 1)  # @14
            y = min(len(b) - 1, j + k // 2 - 1)  # @15
            if a[x] <= b[y]:  # @16
                k -= x - i + 1  # @17
                i = x + 1  # @18
            else:  # @19
                k -= y - j + 1  # @20
                j = y + 1  # @21
        value = b[j + k - 1] if i == len(a) else a[i + k - 1] if j == len(b) else min(a[i], b[j])  # @25
        return value  # @26
# %%
def solve(data, s):
    a = data.ints()
    b = data.ints()
    data.check(len(a) + len(b) > 0, '不能同时为空')
    for x in [a, b]:
        for i in range(1, len(x)):
            data.check(x[i - 1] <= x[i], '两个数组均需非递减')
    return s.findMedianSortedArrays(a, b)
