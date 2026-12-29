class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def findDuplicates(self, nums: list[int]) -> list[int]:  # @5
        ans = []  # @6
        for i in range(len(nums)):  # @7
            value = abs(nums[i])  # @8
            pos = value - 1  # @9
            if nums[pos] < 0:  # @10
                ans.append(value)  # @11
            else:  # @12
                nums[pos] = -nums[pos]  # @13
        for i in range(len(nums)):  # @16
            nums[i] = abs(nums[i])  # @17
        return ans  # @19
# %%
def solve(data, s):
    nums = data.ints()
    data.check(0 <= len(nums) and len(nums) <= 64, "nums 长度应在 0 到 64 之间。")
    for item in nums:
        data.check(1 <= item and item <= 64, "nums 每个值应在 1 至 64 之间。")
    freq = [0] * (len(nums) + 1)
    for x in nums:
        data.check(x <= len(nums), "数值不能超过数组长度。")
        freq[x] += 1
        data.check(freq[x] <= 2, "每个值最多出现两次。")
    return s.findDuplicates(nums)
