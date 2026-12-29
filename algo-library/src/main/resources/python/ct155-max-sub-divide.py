class Solution:  # @4 把解法和辅助方法放在同一类中。
    def maxSubArray(self, nums: list[int]) -> int:  # @5
        return self.solve(nums, 0, len(nums))[3]  # @6

    def solve(self, nums: list[int], lo: int, hi: int) -> list[int]:  # @8
        if hi - lo == 1:  # @9
            x = nums[lo]  # @10
            return [x, x, x, x]  # @11
        mid = (lo + hi) // 2  # @13
        a = self.solve(nums, lo, mid)  # @14
        b = self.solve(nums, mid, hi)  # @15
        subtotal = a[0] + b[0]  # @16
        prefix = max(a[1], a[0] + b[1])  # @17
        suffix = max(b[2], a[2] + b[0])  # @18
        best = max(max(a[3], b[3]), a[2] + b[1])  # @19
        return [subtotal, prefix, suffix, best]  # @20
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) >= 1 and len(a) <= 80, '请输入 1～80 个整数，子数组必须非空')
    for v in a:
        data.range(v, -10000000, 10000000)
    return s.maxSubArray(a)
