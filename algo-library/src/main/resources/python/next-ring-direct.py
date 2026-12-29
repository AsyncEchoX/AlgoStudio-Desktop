class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def nextGreaterElements(self, nums: list[int]) -> list[int]:  # @5
        n = len(nums)  # @6
        ans = [0] * n  # @7
        ans[:] = [-1] * len(ans)  # @8
        for i in range(n):  # @9
            for step in range(1, n):  # @10
                j = (i + step) % n  # @11
                if nums[j] > nums[i]:  # @12
                    ans[i] = nums[j]  # @13
                    break  # @14
        return ans  # @18
# %%
def solve(data, s):
    nums = data.ints()
    data.check(0 <= len(nums) and len(nums) <= 64, "nums 长度应在 0 到 64 之间。")
    for item in nums:
        data.check(-1000000 <= item and item <= 1000000, "nums 每个值应在 -1000000 至 1000000 之间。")
    return s.nextGreaterElements(nums)
