class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def subarraysWithKDistinct(self, nums: list[int], k: int) -> int:  # @5
        first = self.atMost(nums, k)  # @6
        second = self.atMost(nums, k - 1)  # @7
        return first - second  # @8

    def atMost(self, nums: list[int], limit: int) -> int:  # @11
        freq = {}  # @12
        left = 0  # @13
        count = 0  # @14
        for right in range(len(nums)):  # @15
            x = nums[right]  # @16
            freq[x] = freq.get(x, 0) + 1  # @17
            while len(freq) > limit:  # @18
                drop = nums[left]  # @19
                freq[drop] -= 1  # @20
                if freq[drop] == 0:  # @21
                    freq.pop(drop, None)  # @22
                left += 1  # @24
            count += right - left + 1  # @26
        return count  # @28
# %%
def solve(data, s):
    nums = data.ints()
    k = data.num()
    data.check(0 <= len(nums) and len(nums) <= 48, "nums 长度应在 0 到 48 之间。")
    for item in nums:
        data.check(-2147483648 <= item and item <= 2147483647, "nums 每个值应在 -2147483648 至 2147483647 之间。")
    data.check(1 <= k and k <= 64, "k 取值为 1 至 64。")
    return s.subarraysWithKDistinct(nums, k)
