class Solution:  # @4 把解法和辅助方法放在同一类中。
    def swap(self, a: list[int], i: int, j: int) -> None:  # @5
        tmp = a[i]  # @6
        a[i] = a[j]  # @7
        a[j] = tmp  # @8

    def nextPermutation(self, nums: list[int]) -> None:  # @11
        n = len(nums)  # @12
        if n < 2:  # @13
            return  # @14
        i = n - 2  # @16
        while i >= 0 and nums[i] >= nums[i + 1]:  # @17
            i -= 1  # @18
        if i >= 0:  # @20
            j = n - 1  # @21
            while nums[j] <= nums[i]:  # @22
                j -= 1  # @23
            self.swap(nums, i, j)  # @25
        left = i + 1  # @- 把右侧计算结果保存到 left。
        right = n - 1  # @- 把右侧计算结果保存到 right。
        while left < right:  # @27
            self.swap(nums, left, right)  # @28
            left += 1  # @- 更新 left，供下一步使用。
            right -= 1  # @- 更新 right，供下一步使用。
        return  # @30
# %%
def solve(data, s):
    a = data.ints()
    s.nextPermutation(a)
    return a
