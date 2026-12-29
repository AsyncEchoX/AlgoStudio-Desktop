class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def maxCoins(self, nums: list[int]) -> int:  # @5
        n = len(nums)  # @6
        a = [0] * (n + 2)  # @7
        a[0] = 1  # @8
        a[n + 1] = 1  # @9
        for i in range(n):  # @10
            a[i + 1] = nums[i]  # @11
        memo = [[0] * (n + 2) for _ in range(n + 2)]  # @13
        for i in range(n + 2):  # @14
            memo[i][:] = [-1] * len(memo[i])  # @15
        best = self.solveRange(a, 0, n + 1, memo)  # @17
        return best  # @18

    def solveRange(self, a: list[int], left: int, right: int, memo: list[list[int]]) -> int:  # @21
        if left + 1 >= right:  # @22
            return 0  # @23
        if memo[left][right] >= 0:  # @25
            return memo[left][right]  # @26
        best = 0  # @28
        for last in range(left + 1, right):  # @29
            before = self.solveRange(a, left, last, memo)  # @30
            after = self.solveRange(a, last, right, memo)  # @31
            best = max(best, before + after + a[left] * a[last] * a[right])  # @32
        memo[left][right] = best  # @34
        return best  # @35
# %%
def solve(data, s):
    nums = data.ints()
    data.check(0 <= len(nums) and len(nums) <= 13, "nums 长度应在 0 到 13 之间。")
    for item in nums:
        data.check(0 <= item and item <= 100, "nums 每个值应在 0 至 100 之间。")
    return s.maxCoins(nums)
