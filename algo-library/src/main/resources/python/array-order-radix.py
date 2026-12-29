class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def sortArray(self, nums: list[int]) -> list[int]:  # @5
        if len(nums) < 2:  # @6
            return nums  # @7
        buffer = [0] * (len(nums))  # @9
        for shift in range(0, 32, 4):  # @10
            counts = [0] * 16  # @11
            for x in nums:  # @12
                key = (x + 2147483648 >> shift) & 15  # @13
                counts[key] += 1  # @14
            for i in range(1, 16):  # @16
                counts[i] += counts[i - 1]  # @17
            for i in range(len(nums) - 1, -1, -1):  # @19
                key = (nums[i] + 2147483648 >> shift) & 15  # @20
                counts[key] -= 1  # @21
                buffer[counts[key]] = nums[i]  # @22
            for i in range(len(nums)):  # @24
                nums[i] = buffer[i]  # @25
        return nums  # @28
# %%
def solve(data, s):
    nums = data.ints()
    data.check(len(nums) <= 80, "演示最多 80 项。")
    return s.sortArray(nums)
