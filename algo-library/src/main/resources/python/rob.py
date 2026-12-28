class Solution:  # @4 把解法和辅助方法放在同一类中。
    def rob(self, nums: list[int]) -> int:  # @5
        n = len(nums)  # @6
        dp = [0] * (n + 1)  # @7
        dp[0] = 0  # @8
        if n > 0:  # @9
            dp[1] = dp[0] + nums[0]  # @10
        for i in range(2, n + 1):  # @12
            take = dp[i - 2] + nums[i - 1]  # @13
            skip = dp[i - 1]  # @14
            dp[i] = max(take, skip)  # @15
        picked = []  # @17
        i = n  # @18
        while i > 0:  # @19
            if dp[i] == dp[i - 1]:  # @20
                i -= 1  # @21
            else:  # @22
                picked.append(i - 1)  # @23
                i = max(0, i - 2)  # @24
        picked.reverse()  # @27
        return dp[n]  # @28
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) <= 80, '最多演示 80 间房')
    for x in a:
        data.range(x, 0, 10000000)
    return s.rob(a)
