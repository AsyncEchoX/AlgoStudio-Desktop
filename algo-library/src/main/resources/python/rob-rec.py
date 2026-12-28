class Solution:  # @4 把解法和辅助方法放在同一类中。
    def rob(self, nums: list[int]) -> int:  # @5
        answer = self.dfs(nums, len(nums))  # @6
        return answer  # @7

    def dfs(self, nums: list[int], i: int) -> int:  # @10
        if i == 0:  # @11
            return 0  # @12
        if i == 1:  # @14
            return nums[0]  # @15
        take = self.dfs(nums, i - 2) + nums[i - 1]  # @17
        skip = self.dfs(nums, i - 1)  # @18
        best = max(take, skip)  # @19
        return best  # @20
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) <= 12, '最多演示 12 项')
    for x in a:
        data.range(x, 0, 10000000)
    return s.rob(a)
