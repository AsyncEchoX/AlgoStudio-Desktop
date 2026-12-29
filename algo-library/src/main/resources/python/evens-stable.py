class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def sortArrayByParity(self, nums: list[int]) -> list[int]:  # @5
        out = [0] * (len(nums))  # @6
        write = 0  # @7
        for parity in range(2):  # @8
            for x in nums:  # @9
                if x % 2 == parity:  # @10
                    out[write] = x  # @11
                    write += 1  # @12
        return out  # @16
# %%
def solve(data, s):
    nums = data.ints()
    data.check(0 <= len(nums) and len(nums) <= 64, "nums 长度应在 0 到 64 之间。")
    for item in nums:
        data.check(0 <= item and item <= 1000000, "nums 每个值应在 0 至 1000000 之间。")
    return s.sortArrayByParity(nums)
