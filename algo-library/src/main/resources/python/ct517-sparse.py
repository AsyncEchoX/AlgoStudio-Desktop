class Solution:  # @4 封装解法，每次处理一组独立输入。
    def deleteAndEarn(self, nums: list[int]) -> int:  # @5
        a = nums.copy()  # @6
        a.sort()  # @7
        i = 0  # @8
        prev = -1  # @9
        take = 0  # @10
        skip = 0  # @11
        while i < len(a):  # @12
            x = a[i]  # @13
            gain = 0  # @14
            while i < len(a) and a[i] == x:  # @15
                gain += x  # @16
                i += 1  # @17
            best = max(take, skip)  # @19
            take = gain + (skip if x == prev + 1 else best)  # @20
            skip = best  # @21
            prev = x  # @22
        return max(take, skip)  # @24
# %%
def solve(data, s):
    nums = data.ints()
    data.range(len(nums), 1, 64)
    for x in nums:
        data.range(x, 1, 100)
    return s.deleteAndEarn(nums)
