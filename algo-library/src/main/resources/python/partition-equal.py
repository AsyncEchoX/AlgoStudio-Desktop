class Solution:  # @4 把解法和辅助方法放在同一类中。
    def canPartition(self, nums: list[int]) -> bool:  # @5
        subtotal = sum(nums)  # @6
        if subtotal % 2 != 0:  # @7
            return False  # @8
        target = subtotal // 2  # @10
        dp = [False] * (target + 1)  # @11
        dp[0] = True  # @12
        for i in range(len(nums)):  # @13
            x = nums[i]  # @14
            for c in range(target, x - 1, -1):  # @15
                dp[c] |= dp[c - x]  # @16
            if dp[target]:  # @18
                return True  # @19
        return False  # @22
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) > 0 and len(a) <= 32, '请输入 1～32 个正整数')
    for x in a:
        data.range(x, 1, 160)
    data.check(sum(a) <= 160, '演示时总和不能超过 160')
    return s.canPartition(a)
