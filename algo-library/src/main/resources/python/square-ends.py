class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def sortedSquares(self, nums: list[int]) -> list[int]:  # @5
        n = len(nums)  # @6
        ans = [0] * n  # @7
        left = 0  # @8
        right = n - 1  # @9
        for i in range(n - 1, -1, -1):  # @10
            a = nums[left] * nums[left]  # @11
            b = nums[right] * nums[right]  # @12
            if a > b:  # @13
                ans[i] = a  # @14
                left += 1  # @15
            else:  # @16
                ans[i] = b  # @17
                right -= 1  # @18
        return ans  # @21
# %%
def solve(data, s):
    nums = data.ints()
    data.check(0 <= len(nums) and len(nums) <= 64, "nums 长度应在 0 到 64 之间。")
    for item in nums:
        data.check(-46340 <= item and item <= 46340, "nums 每个值应在 -46340 至 46340 之间。")
    for z in range(1, len(nums)):
        data.check(nums[z - 1] <= nums[z], "输入需要非递减。")
    return s.sortedSquares(nums)
