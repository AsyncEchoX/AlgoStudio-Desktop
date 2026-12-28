class Solution:  # @4 把解法和辅助方法放在同一类中。
    def maxSubArray(self, a: list[int]) -> int:  # @5
        subtotal, low, best = 0, 0, a[0]  # @6
        for i in range(len(a)):  # @7
            subtotal += a[i]  # @8
            best = max(best, subtotal - low)  # @9
            low = min(low, subtotal)  # @10
        return best  # @12
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) >= 1 and len(a) <= 80, '请输入 1～80 个整数，子数组必须非空')
    for v in a:
        data.range(v, -10000000, 10000000)
    return s.maxSubArray(a)
