class Solution:  # @4 封装解法，每次处理一组独立输入。
    def deleteAndEarn(self, nums: list[int]) -> int:  # @5
        maxValue = 0  # @6
        for x in nums:  # @7
            maxValue = max(maxValue, x)  # @8
        gain = [0] * (maxValue + 1)  # @10
        for x in nums:  # @11
            gain[x] += x  # @12
        older = 0  # @14
        best = 0  # @15
        for x in range(1, maxValue + 1):  # @16
            next = max(best, older + gain[x])  # @17
            older = best  # @18
            best = next  # @19
        return best  # @21
# %%
def solve(data, s):
    nums = data.ints()
    data.range(len(nums), 1, 64)
    for x in nums:
        data.range(x, 1, 100)
    return s.deleteAndEarn(nums)
