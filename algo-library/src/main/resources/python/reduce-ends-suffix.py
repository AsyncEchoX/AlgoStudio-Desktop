class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def minOperations(self, nums: list[int], x: int) -> int:  # @5
        prefix = {}  # @6
        prefix[0] = 0  # @7
        n = len(nums)  # @8
        total = 0  # @9
        for i in range(n):  # @10
            total += nums[i]  # @11
            prefix[total] = i + 1  # @12
        best = n + 1  # @14
        suffix = 0  # @15
        for count in range(n + 1):  # @16
            if count > 0:  # @17
                suffix += nums[n - count]  # @18
            need = x - suffix  # @20
            if need in prefix and prefix[need] + count <= n:  # @21
                best = min(best, prefix[need] + count)  # @22
        return -1 if best > n else best  # @25
# %%
def solve(data, s):
    nums = data.ints()
    x = data.num()
    data.check(1 <= len(nums) and len(nums) <= 60, "nums 长度应在 1 到 60 之间。")
    for item in nums:
        data.check(1 <= item and item <= 1000000, "nums 每个值应在 1 至 1000000 之间。")
    data.check(0 <= x and x <= 1000000000, "x 取值为 0 至 1000000000。")
    return s.minOperations(nums, x)
