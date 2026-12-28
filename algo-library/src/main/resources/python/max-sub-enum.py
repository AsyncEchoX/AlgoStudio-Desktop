class Solution:  # @4 把解法和辅助方法放在同一类中。
    def maxSubArray(self, a: list[int]) -> int:  # @5
        best = a[0]  # @6
        for i in range(len(a)):  # @7
            subtotal = 0  # @8
            for j in range(i, len(a)):  # @9
                subtotal += a[j]  # @10
                best = max(best, subtotal)  # @11
        return best  # @14
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) >= 1 and len(a) <= 80, '请输入 1～80 个整数，子数组必须非空')
    for v in a:
        data.range(v, -10000000, 10000000)
    return s.maxSubArray(a)
