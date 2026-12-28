class Solution:  # @4 把解法和辅助方法放在同一类中。
    def rob(self, nums: list[int]) -> int:  # @5
        n = len(nums)  # @6
        memo = [0] * (n + 1)  # @7
        memo[:] = [-1] * len(memo)  # @8
        memo[0] = 0  # @9
        if n > 0:  # @10
            memo[1] = nums[0]  # @11
        answer = self.dfs(nums, n, memo)  # @13
        return answer  # @14

    def dfs(self, a: list[int], i: int, memo: list[int]) -> int:  # @17
        if memo[i] >= 0:  # @18
            return memo[i]  # @19
        take = self.dfs(a, i - 2, memo) + a[i - 1]  # @21
        skip = self.dfs(a, i - 1, memo)  # @22
        memo[i] = max(take, skip)  # @23
        return memo[i]  # @24
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) <= 80, '最多演示 80 项')
    for x in a:
        data.range(x, 0, 10000000)
    return s.rob(a)
