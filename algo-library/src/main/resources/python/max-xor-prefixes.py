class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def findMaximumXOR(self, nums: list[int]) -> int:  # @5
        maximum = 0  # @6
        for x in nums:  # @7
            maximum = max(maximum, x)  # @8
        shift = 30  # @10
        while shift > 0 and (maximum >> shift) == 0:  # @11
            shift -= 1  # @12
        best = 0  # @14
        for bit in range(shift, -1, -1):  # @15
            best = best << 1  # @16
            candidate = best | 1  # @17
            seen = set()  # @18
            for value in nums:  # @19
                prefix = value >> bit  # @20
                if prefix ^ candidate in seen:  # @21
                    best = candidate  # @22
                    break  # @23
                seen.add(prefix)  # @25
        return best  # @28
# %%
def solve(data, s):
    nums = data.ints()
    data.check(1 <= len(nums) and len(nums) <= 16, "nums 长度应在 1 到 16 之间。")
    for item in nums:
        data.check(0 <= item and item <= 2147483647, "nums 每个值应在 0 至 2147483647 之间。")
    return s.findMaximumXOR(nums)
