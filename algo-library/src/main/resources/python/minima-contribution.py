class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def sumSubarrayMins(self, nums: list[int]) -> int:  # @5
        stack = []  # @6
        total = 0  # @7
        for right in range(len(nums) + 1):  # @8
            while len(stack) > 0 and (right == len(nums) or nums[stack[-1]] >= nums[right]):  # @9
                mid = stack[-1]  # @10
                stack.pop()  # @11
                left = stack[-1] if len(stack) > 0 else -1  # @12
                ways = (mid - left) * (right - mid)  # @13
                total = (total + nums[mid] * ways) % 1000000007  # @14
            if right < len(nums):  # @16
                stack.append(right)  # @17
        return total  # @20
# %%
def solve(data, s):
    nums = data.ints()
    data.check(1 <= len(nums) and len(nums) <= 56, "nums 长度应在 1 到 56 之间。")
    for item in nums:
        data.check(1 <= item and item <= 1000000000, "nums 每个值应在 1 至 1000000000 之间。")
    return s.sumSubarrayMins(nums)
