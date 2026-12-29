class Solution:  # @4 封装解法，每次处理一组独立输入。
    def numSubarrayProductLessThanK(self, nums: list[int], k: int) -> int:  # @5
        total = 0  # @6
        for left in range(len(nums)):  # @7
            product = 1  # @8
            for right in range(left, len(nums)):  # @9
                product *= nums[right]  # @10
                if product >= k:  # @11
                    break  # @12
                total += 1  # @14
        return total  # @17
# %%
def solve(data, s):
    nums = data.ints()
    data.range(len(nums), 1, 64)
    for x in nums:
        data.range(x, 1, 1000)
    return s.numSubarrayProductLessThanK(nums, data.range(data.num(), 0, 1000000))
