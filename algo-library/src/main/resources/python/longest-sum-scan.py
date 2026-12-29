class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def maxSubArrayLen(self, nums: list[int], k: int) -> int:  # @5
        best = 0  # @6
        for left in range(len(nums)):  # @7
            if len(nums) - left <= best:  # @8
                break  # @9
            total = 0  # @11
            for right in range(left, len(nums)):  # @12
                total += nums[right]  # @13
                if total == k:  # @14
                    best = max(best, right - left + 1)  # @15
        return best  # @19
# %%
def solve(data, s):
    nums = data.ints()
    k = data.num()
    data.check(0 <= len(nums) and len(nums) <= 48, "nums 长度应在 0 到 48 之间。")
    for item in nums:
        data.check(-1000000 <= item and item <= 1000000, "nums 每个值应在 -1000000 至 1000000 之间。")
    data.check(-100000000 <= k and k <= 100000000, "k 取值为 -100000000 至 100000000。")
    return s.maxSubArrayLen(nums, k)
