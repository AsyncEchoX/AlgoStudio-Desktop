class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def findMaxLength(self, nums: list[int]) -> int:  # @5
        n = len(nums)  # @6
        first = [0] * (2 * n + 1)  # @7
        first[:] = [-1] * len(first)  # @8
        first[n] = 0  # @9
        balance = 0  # @10
        best = 0  # @11
        for i in range(n):  # @12
            balance += 1 if nums[i] == 1 else -1  # @13
            slot = balance + n  # @14
            if first[slot] < 0:  # @15
                first[slot] = i + 1  # @16
            else:  # @17
                best = max(best, i + 1 - first[slot])  # @18
        return best  # @21
# %%
def solve(data, s):
    nums = data.ints()
    data.check(0 <= len(nums) and len(nums) <= 64, "nums 长度应在 0 到 64 之间。")
    for item in nums:
        data.check(0 <= item and item <= 1, "nums 每个值应在 0 至 1 之间。")
    return s.findMaxLength(nums)
