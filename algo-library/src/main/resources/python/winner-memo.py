class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def predictTheWinner(self, nums: list[int]) -> bool:  # @5
        n = len(nums)  # @6
        known = [[False] * n for _ in range(n)]  # @7
        memo = [[0] * n for _ in range(n)]  # @8
        result = self.score(nums, 0, n - 1, known, memo)  # @9
        return result >= 0  # @10

    def score(self, nums: list[int], left: int, right: int, known: list[list[bool]], memo: list[list[int]]) -> int:  # @13
        if left == right:  # @14
            return nums[left]  # @15
        if known[left][right]:  # @17
            return memo[left][right]  # @18
        a = self.score(nums, left + 1, right, known, memo)  # @20
        b = self.score(nums, left, right - 1, known, memo)  # @21
        memo[left][right] = max(nums[left] - a, nums[right] - b)  # @22
        known[left][right] = True  # @23
        return memo[left][right]  # @24
# %%
def solve(data, s):
    nums = data.ints()
    data.check(1 <= len(nums) and len(nums) <= 20, "nums 长度应在 1 到 20 之间。")
    for item in nums:
        data.check(0 <= item and item <= 10000000, "nums 每个值应在 0 至 10000000 之间。")
    return s.predictTheWinner(nums)
