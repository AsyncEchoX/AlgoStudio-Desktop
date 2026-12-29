class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def nextGreaterElements(self, nums: list[int]) -> list[int]:  # @5
        n = len(nums)  # @6
        ans = [0] * n  # @7
        ans[:] = [-1] * len(ans)  # @8
        stack = []  # @9
        for step in range(2 * n):  # @10
            i = step % n  # @11
            while len(stack) > 0 and nums[stack[-1]] < nums[i]:  # @12
                pos = stack[-1]  # @13
                stack.pop()  # @14
                ans[pos] = nums[i]  # @15
            if step < n:  # @17
                stack.append(i)  # @18
        return ans  # @21
# %%
def solve(data, s):
    nums = data.ints()
    data.check(0 <= len(nums) and len(nums) <= 64, "nums 长度应在 0 到 64 之间。")
    for item in nums:
        data.check(-1000000 <= item and item <= 1000000, "nums 每个值应在 -1000000 至 1000000 之间。")
    return s.nextGreaterElements(nums)
