class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def findTargetSumWays(self, nums: list[int], target: int) -> int:  # @5
        total = 0  # @6
        for x in nums:  # @7
            total += x  # @8
        diff = total - abs(target)  # @10
        if diff < 0 or diff % 2 != 0:  # @11
            return 0  # @12
        capacity = diff // 2  # @14
        dp = [0] * (capacity + 1)  # @15
        dp[0] = 1  # @16
        for x in nums:  # @17
            for j in range(capacity, x - 1, -1):  # @18
                dp[j] += dp[j - x]  # @19
        return dp[capacity]  # @22
# %%
def solve(data, s):
    nums = data.ints()
    target = data.num()
    data.check(0 <= len(nums) and len(nums) <= 15, "nums 长度应在 0 到 15 之间。")
    for item in nums:
        data.check(0 <= item and item <= 40, "nums 每个值应在 0 至 40 之间。")
    data.check(-10000 <= target and target <= 10000, "target 取值为 -10000 至 10000。")
    sumIn = 0
    for vIn in nums:
        sumIn += vIn
    data.check(sumIn <= 96, "数组元素之和不能超过 96。")
    return s.findTargetSumWays(nums, target)
