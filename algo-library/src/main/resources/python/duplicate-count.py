class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def findDuplicate(self, nums: list[int]) -> int:  # @5
        left = 1  # @6
        right = len(nums) - 1  # @7
        while left < right:  # @8
            mid = (left + right) // 2  # @9
            count = 0  # @10
            for num in nums:  # @11
                if num <= mid:  # @12
                    count += 1  # @13
            if count > mid:  # @16
                right = mid  # @17
            else:  # @18
                left = mid + 1  # @19
        return left  # @22
# %%
def solve(data, s):
    nums = data.ints()
    data.check(len(nums) >= 2, "至少需要两个数。")
    return s.findDuplicate(nums)
