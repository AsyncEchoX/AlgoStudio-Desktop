class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def minOperations(self, nums: list[int], x: int) -> int:  # @5
        target = 0  # @6
        for value in nums:  # @7
            target += value  # @8
        target -= x  # @10
        if target < 0:  # @11
            return -1  # @12
        left = 0  # @14
        current = 0  # @15
        best = 0 if target == 0 else -1  # @16
        for right in range(len(nums)):  # @17
            current += nums[right]  # @18
            while current > target:  # @19
                current -= nums[left]  # @20
                left += 1  # @21
            if current == target:  # @23
                best = max(best, right - left + 1)  # @24
        return -1 if best < 0 else len(nums) - best  # @27
# %%
def solve(data, s):
    nums = data.ints()
    x = data.num()
    data.check(1 <= len(nums) and len(nums) <= 60, "nums 长度应在 1 到 60 之间。")
    for item in nums:
        data.check(1 <= item and item <= 1000000, "nums 每个值应在 1 至 1000000 之间。")
    data.check(0 <= x and x <= 1000000000, "x 取值为 0 至 1000000000。")
    return s.minOperations(nums, x)
