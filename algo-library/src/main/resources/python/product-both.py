class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def productExceptSelf(self, nums: list[int]) -> list[int]:  # @5
        n = len(nums)  # @6
        left = [0] * n  # @7
        right = [0] * n  # @8
        ans = [0] * n  # @9
        if n == 0:  # @10
            return ans  # @11
        left[0] = 1  # @13
        right[n - 1] = 1  # @14
        for i in range(1, n):  # @15
            left[i] = left[i - 1] * nums[i - 1]  # @16
        for j in range(n - 2, -1, -1):  # @18
            right[j] = right[j + 1] * nums[j + 1]  # @19
        for i in range(n):  # @21
            ans[i] = left[i] * right[i]  # @22
        return ans  # @24
# %%
def solve(data, s):
    nums = data.ints()
    return s.productExceptSelf(nums)
