class Solution:  # @4 把解法和辅助方法放在同一类中。
    def findMaxAverage(self, nums: list[int], k: int) -> float:  # @5
        subtotal, best = 0, (-2**63)  # @6 窗口和从零开始。best 先取低于合法窗口和的值，全负数组也能更新。
        for i in range(len(nums)):  # @7
            subtotal += nums[i]  # @8
            if i >= k:  # @9
                subtotal -= nums[i - k]  # @10
            if i + 1 >= k:  # @12
                best = max(best, subtotal)  # @13
        return float(best) / k  # @16
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) > 0, '数组必须非空')
    return s.findMaxAverage(a, data.range(data.num(), 1, len(a)))
