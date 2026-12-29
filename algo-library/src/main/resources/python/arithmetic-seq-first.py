class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def longestArithSeqLength(self, nums: list[int]) -> int:  # @5
        best = min(1, len(nums))  # @6
        for i in range(len(nums)):  # @7
            if len(nums) - i <= best:  # @8
                break  # @9
            for j in range(i + 1, len(nums)):  # @11
                diff = nums[j] - nums[i]  # @12
                prev = nums[j]  # @13
                length = 2  # @14
                for p in range(j + 1, len(nums)):  # @15
                    if nums[p] - prev == diff:  # @16
                        length += 1  # @17
                        prev = nums[p]  # @18
                best = max(best, length)  # @21
        return best  # @24
# %%
def solve(data, s):
    nums = data.ints()
    data.check(0 <= len(nums) and len(nums) <= 17, "nums 长度应在 0 到 17 之间。")
    for item in nums:
        data.check(-2147483648 <= item and item <= 2147483647, "nums 每个值应在 -2147483648 至 2147483647 之间。")
    return s.longestArithSeqLength(nums)
