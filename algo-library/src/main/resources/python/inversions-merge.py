class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def reversePairs(self, nums: list[int]) -> int:  # @5
        buffer = [0] * (len(nums))  # @6
        total = self.count(nums, buffer, 0, len(nums))  # @7
        return total  # @8

    def count(self, nums: list[int], buffer: list[int], left: int, right: int) -> int:  # @11
        if right - left <= 1:  # @12
            return 0  # @13
        mid = (left + right) // 2  # @15
        total = self.count(nums, buffer, left, mid)  # @16
        total += self.count(nums, buffer, mid, right)  # @17
        i = left  # @18
        j = mid  # @19
        for k in range(left, right):  # @20
            if i < mid and (j == right or nums[i] <= nums[j]):  # @21
                buffer[k] = nums[i]  # @22
                i += 1  # @23
            else:  # @24
                total += mid - i  # @25
                buffer[k] = nums[j]  # @26
                j += 1  # @27
        for k in range(left, right):  # @30
            nums[k] = buffer[k]  # @31
        return total  # @33
# %%
def solve(data, s):
    nums = data.ints()
    data.check(0 <= len(nums) and len(nums) <= 64, "nums 长度应在 0 到 64 之间。")
    for item in nums:
        data.check(-1000000 <= item and item <= 1000000, "nums 每个值应在 -1000000 至 1000000 之间。")
    return s.reversePairs(nums)
