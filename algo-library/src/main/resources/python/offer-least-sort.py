class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def smallestK(self, nums: list[int], k: int) -> list[int]:  # @5
        if k == 0:  # @6
            return [0] * 0  # @7
        nums.sort()  # @9
        result = nums[:k]  # @10
        return result  # @11
# %%
def solve(data, s):
    nums = data.ints()
    k = data.num()
    data.check(0 <= len(nums) and len(nums) <= 48, "nums 长度应在 0 到 48 之间。")
    for item in nums:
        data.check(-10000 <= item and item <= 10000, "nums 每个值应在 -10000 至 10000 之间。")
    data.check(0 <= k and k <= len(nums), "k 应在 0 与数组长度之间。")
    return s.smallestK(nums, k)
