class Solution:  # @4 把解法和辅助方法放在同一类中。
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:  # @5
        left, best = 0, len(nums) + 1  # @6
        subtotal = 0  # @7
        for right in range(len(nums)):  # @8
            subtotal += nums[right]  # @9
            while subtotal >= target:  # @10
                best = min(best, right - left + 1)  # @11
                subtotal -= nums[left]  # @12
                left += 1  # @- 更新 left，供下一步使用。
        return 0 if best > len(nums) else best  # @15
# %%
def solve(data, s):
    a = data.ints()
    for x in a:
        data.check(x > 0, '此窗口算法需要所有元素都是正数')
    target = data.range(data.num(), 1, (2**31 - 1))
    return s.minSubArrayLen(target, a)
