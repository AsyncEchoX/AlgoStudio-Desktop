class Solution:  # @4 把解法和辅助方法放在同一类中。
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:  # @5
        ans = [0] * (len(nums) - k + 1)  # @6
        left = 0  # @- 把右侧计算结果保存到 left。
        while left + k <= len(nums):  # @7
            best = nums[left]  # @8
            for j in range(left + 1, left + k):  # @9
                best = max(best, nums[j])  # @10
            ans[left] = best  # @12
            left += 1  # @- 更新 left，供下一步使用。
        return ans  # @14
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) > 0, '数组必须非空')
    k = data.range(data.num(), 1, len(a))
    return s.maxSlidingWindow(a, k)
