class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def smallSum(self, nums: list[int]) -> int:  # @5
        temp = [0] * (len(nums))  # @6
        total = self.divide(nums, temp, 0, len(nums))  # @7
        return total  # @8

    def divide(self, nums: list[int], temp: list[int], left: int, right: int) -> int:  # @11
        if right - left < 2:  # @12
            return 0  # @13
        mid = (left + right) // 2  # @15
        first = self.divide(nums, temp, left, mid)  # @16
        second = self.divide(nums, temp, mid, right)  # @17
        total = first + second  # @18
        i = left  # @19
        j = mid  # @20
        for pos in range(left, right):  # @21
            if i < mid and (j == right or nums[i] < nums[j]):  # @22
                total += nums[i] * (right - j)  # @23
                temp[pos] = nums[i]  # @24
                i += 1  # @25
            else:  # @26
                temp[pos] = nums[j]  # @27
                j += 1  # @28
        for pos in range(left, right):  # @31
            nums[pos] = temp[pos]  # @32
        return total  # @34
# %%
def solve(data, s):
    nums = data.ints()
    data.check(0 <= len(nums) and len(nums) <= 36, "nums 长度应在 0 到 36 之间。")
    for item in nums:
        data.check(-2000000000 <= item and item <= 2000000000, "nums 每个值应在 -2000000000 至 2000000000 之间。")
    return s.smallSum(nums)
