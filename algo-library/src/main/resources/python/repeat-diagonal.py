class Solution:  # @4 把解法和辅助方法放在同一类中。
    def findLength(self, a: list[int], b: list[int]) -> int:  # @5
        m, n = len(a), len(b)  # @6
        best = 0  # @7
        for delta in range(1 - n, m):  # @8
            i, j = max(0, delta), max(0, -delta)  # @9
            span = 0  # @10
            while i < m and j < n:  # @11
                span = span + 1 if a[i] == b[j] else 0  # @12
                if span > best:  # @13
                    best = span  # @14
                i += 1  # @16
                j += 1  # @17
        return best  # @20
# %%
def solve(data, s):
    a = data.ints()
    b = data.ints()
    for x in [a, b]:
        data.check(len(x) <= 64, '每行最多 64 项')
        for v in x:
            data.range(v, 0, 100)
    return s.findLength(a, b)
