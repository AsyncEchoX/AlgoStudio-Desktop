class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def triangleNumber(self, nums: list[int]) -> int:  # @5
        nums.sort()  # @6
        count = 0  # @7
        for i in range(len(nums)):  # @8
            for j in range(i + 1, len(nums)):  # @9
                left = j + 1  # @10
                right = len(nums)  # @11
                while left < right:  # @12
                    mid = (left + right) // 2  # @13
                    if nums[mid] < nums[i] + nums[j]:  # @14
                        left = mid + 1  # @15
                    else:  # @16
                        right = mid  # @17
                count += left - j - 1  # @20
        return count  # @23
# %%
def solve(data, s):
    nums = data.ints()
    data.check(0 <= len(nums) and len(nums) <= 32, "nums 长度应在 0 到 32 之间。")
    for item in nums:
        data.check(0 <= item and item <= 100000, "nums 每个值应在 0 至 100000 之间。")
    return s.triangleNumber(nums)
