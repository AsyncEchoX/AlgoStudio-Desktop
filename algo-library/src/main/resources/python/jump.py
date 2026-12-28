class Solution:  # @4 把解法和辅助方法放在同一类中。
    def canJump(self, nums: list[int]) -> bool:  # @5
        farthest = 0  # @6
        for i in range(len(nums)):  # @7
            if i > farthest:  # @8
                return False  # @9
            farthest = max(farthest, i + nums[i])  # @11
            if farthest >= len(nums) - 1:  # @12
                return True  # @13
        return False  # @16
# %%
def solve(data, s):
    a = data.ints()
    for x in a:
        data.range(x, 0, 1000000000)
    return s.canJump(a)
