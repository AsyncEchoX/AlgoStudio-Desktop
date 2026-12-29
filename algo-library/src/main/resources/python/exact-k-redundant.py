class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def subarraysWithKDistinct(self, nums: list[int], k: int) -> int:  # @5
        freq = {}  # @6
        left = 0  # @7
        extra = 0  # @8
        result = 0  # @9
        for value in nums:  # @10
            freq[value] = freq.get(value, 0) + 1  # @11
            while len(freq) > k:  # @12
                drop = nums[left]  # @13
                freq[drop] -= 1  # @14
                if freq[drop] == 0:  # @15
                    freq.pop(drop, None)  # @16
                left += 1  # @18
                extra = 0  # @19
            while freq[nums[left]] > 1:  # @21
                freq[nums[left]] -= 1  # @22
                left += 1  # @23
                extra += 1  # @24
            if len(freq) == k:  # @26
                result += extra + 1  # @27
        return result  # @30
# %%
def solve(data, s):
    nums = data.ints()
    k = data.num()
    data.check(0 <= len(nums) and len(nums) <= 48, "nums 长度应在 0 到 48 之间。")
    for item in nums:
        data.check(-2147483648 <= item and item <= 2147483647, "nums 每个值应在 -2147483648 至 2147483647 之间。")
    data.check(1 <= k and k <= 64, "k 取值为 1 至 64。")
    return s.subarraysWithKDistinct(nums, k)
