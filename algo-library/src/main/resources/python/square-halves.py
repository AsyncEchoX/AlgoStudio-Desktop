class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def sortedSquares(self, nums: list[int]) -> list[int]:  # @5
        n = len(nums)  # @6
        ans = [0] * n  # @7
        right = 0  # @8
        while right < n and nums[right] < 0:  # @9
            right += 1  # @10
        left = right - 1  # @12
        for i in range(n):  # @13
            if right == n or left >= 0 and -nums[left] <= nums[right]:  # @14
                ans[i] = nums[left] * nums[left]  # @15
                left -= 1  # @16
            else:  # @17
                ans[i] = nums[right] * nums[right]  # @18
                right += 1  # @19
        return ans  # @22
# %%
def solve(data, s):
    nums = data.ints()
    data.check(0 <= len(nums) and len(nums) <= 64, "nums 长度应在 0 到 64 之间。")
    for item in nums:
        data.check(-46340 <= item and item <= 46340, "nums 每个值应在 -46340 至 46340 之间。")
    for z in range(1, len(nums)):
        data.check(nums[z - 1] <= nums[z], "输入需要非递减。")
    return s.sortedSquares(nums)
