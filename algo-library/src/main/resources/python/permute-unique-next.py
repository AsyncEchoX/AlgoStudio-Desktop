class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def permuteUnique(self, nums: list[int]) -> list[list[int]]:  # @5
        nums.sort()  # @6
        ans = []  # @7
        while True:  # @8
            ans.append(nums.copy())  # @9
            i = len(nums) - 2  # @10
            while i >= 0 and nums[i] >= nums[i + 1]:  # @11
                i -= 1  # @12
            if i < 0:  # @14
                break  # @15
            j = len(nums) - 1  # @17
            while nums[j] <= nums[i]:  # @18
                j -= 1  # @19
            saved = nums[i]  # @21
            nums[i] = nums[j]  # @22
            nums[j] = saved  # @23
            left = i + 1  # @24
            right = len(nums) - 1  # @25
            while left < right:  # @26
                value = nums[left]  # @27
                nums[left] = nums[right]  # @28
                nums[right] = value  # @29
                left += 1  # @30
                right -= 1  # @31
        return ans  # @34
# %%
def solve(data, s):
    nums = data.ints()
    data.check(len(nums) <= 5, "最多演示五个数字。")
    return s.permuteUnique(nums)
