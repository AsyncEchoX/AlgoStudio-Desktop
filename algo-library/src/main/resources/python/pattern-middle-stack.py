class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def find132pattern(self, nums: list[int]) -> bool:  # @5
        stack = []  # @6
        middle = -2147483648  # @7
        for i in range(len(nums) - 1, -1, -1):  # @8
            if nums[i] < middle:  # @9
                return True  # @10
            while len(stack) > 0 and stack[-1] < nums[i]:  # @12
                middle = stack[-1]  # @13
                stack.pop()  # @14
            stack.append(nums[i])  # @16
        return False  # @18
# %%
def solve(data, s):
    nums = data.ints()
    data.check(0 <= len(nums) and len(nums) <= 48, "nums 长度应在 0 到 48 之间。")
    for item in nums:
        data.check(-2147483648 <= item and item <= 2147483647, "nums 每个值应在 -2147483648 至 2147483647 之间。")
    return s.find132pattern(nums)
