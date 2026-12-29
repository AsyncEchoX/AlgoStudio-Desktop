class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def longestOnes(self, nums: list[int], k: int) -> int:  # @5
        prefix = [0] * (len(nums) + 1)  # @6
        best = 0  # @7
        for end in range(1, len(nums) + 1):  # @8
            prefix[end] = prefix[end - 1] + 1 - nums[end - 1]  # @9
            left = 0  # @10
            right = end  # @11
            while left < right:  # @12
                mid = (left + right) // 2  # @13
                if prefix[mid] < prefix[end] - k:  # @14
                    left = mid + 1  # @15
                else:  # @16
                    right = mid  # @17
            best = max(best, end - left)  # @20
        return best  # @22
# %%
def solve(data, s):
    nums = data.ints()
    k = data.num()
    data.check(0 <= len(nums) and len(nums) <= 80, "nums 长度应在 0 到 80 之间。")
    for item in nums:
        data.check(0 <= item and item <= 1, "nums 每个值应在 0 至 1 之间。")
    data.check(0 <= k and k <= len(nums), "可改次数不能超过数组长度。")
    return s.longestOnes(nums, k)
