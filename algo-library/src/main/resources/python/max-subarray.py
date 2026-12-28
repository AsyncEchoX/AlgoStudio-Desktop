class Solution:  # @4 把解法和辅助方法放在同一类中。
    def maxSubArray(self, nums: list[int]) -> int:  # @5
        end, best = nums[0], nums[0]  # @6
        start, left, right = 0, 0, 1  # @7
        for i in range(1, len(nums)):  # @8
            if end < 0:  # @9
                start = i  # @10
            end = max(nums[i], end + nums[i])  # @12
            if end > best:  # @13
                best = end  # @14
                left = start  # @15
                right = i + 1  # @16
        return best  # @19
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) >= 1 and len(a) <= 80, '请输入 1～80 个整数，子数组必须非空')
    for v in a:
        data.range(v, -10000000, 10000000)
    return s.maxSubArray(a)
