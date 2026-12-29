class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def splitArray(self, nums: list[int], k: int) -> int:  # @5
        low = 0  # @6
        high = 0  # @7
        for x in nums:  # @8
            low = max(low, x)  # @9
            high += x  # @10
        while low < high:  # @12
            limit = low + (high - low) // 2  # @13
            parts = 1  # @14
            current = 0  # @15
            for x in nums:  # @16
                if current + x > limit:  # @17
                    parts += 1  # @18
                    current = 0  # @19
                current += x  # @21
            if parts <= k:  # @23
                high = limit  # @24
            else:  # @25
                low = limit + 1  # @26
        return low  # @29
# %%
def solve(data, s):
    nums = data.ints()
    k = data.num()
    data.check(1 <= len(nums) and len(nums) <= 20, "nums 长度应在 1 到 20 之间。")
    for item in nums:
        data.check(0 <= item and item <= 1000000, "nums 每个值应在 0 至 1000000 之间。")
    data.check(1 <= k and k <= len(nums), "段数要在 1 到数组长度之间。")
    return s.splitArray(nums, k)
