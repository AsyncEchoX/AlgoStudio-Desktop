class Solution:  # @4 封装解法，每次处理一组独立输入。
    def numSubarrayProductLessThanK(self, nums: list[int], k: int) -> int:  # @5
        total = 0  # @6
        left = 0  # @7
        product = 1  # @8
        for right in range(0, len(nums)):  # @9
            product *= nums[right]  # @10
            while left <= right and product >= k:  # @11
                product //= nums[left]  # @12
                left += 1  # @13
            total += right - left + 1  # @15
        return total  # @17
# %%
def solve(data, s):
    nums = data.ints()
    data.range(len(nums), 1, 64)
    for x in nums:
        data.range(x, 1, 1000)
    return s.numSubarrayProductLessThanK(nums, data.range(data.num(), 0, 1000000))
