class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def lenLongestFibSubseq(self, nums: list[int]) -> int:  # @5
        n = len(nums)  # @6
        dp = [[0] * n for _ in range(n)]  # @7
        best = 0  # @8
        for end in range(2, n):  # @9
            left = 0  # @10
            right = end - 1  # @11
            while left < right:  # @12
                total = nums[left] + nums[right]  # @13
                if total == nums[end]:  # @14
                    length = max(2, dp[left][right]) + 1  # @15
                    dp[right][end] = length  # @16
                    best = max(best, length)  # @17
                    left += 1  # @18
                    right -= 1  # @19
                else:  # @20
                    if total < nums[end]:  # @21
                        left += 1  # @22
                    else:  # @23
                        right -= 1  # @24
        return best  # @29
# %%
def solve(data, s):
    nums = data.ints()
    data.check(0 <= len(nums) and len(nums) <= 20, "nums 长度应在 0 到 20 之间。")
    for item in nums:
        data.check(1 <= item and item <= 1000000000, "nums 每个值应在 1 至 1000000000 之间。")
    for z in range(1, len(nums)):
        data.check(nums[z - 1] < nums[z], "输入需要严格递增。")
    return s.lenLongestFibSubseq(nums)
