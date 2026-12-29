class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def exchange(self, nums: list[int]) -> list[int]:  # @5
        ans = [0] * (len(nums))  # @6
        pos = 0  # @7
        for parity in range(1, -1, -1):  # @8
            for x in nums:  # @9
                if (x & 1) == parity:  # @10
                    ans[pos] = x  # @11
                    pos += 1  # @12
        return ans  # @16
# %%
def solve(data, s):
    nums = data.ints()
    data.check(0 <= len(nums) and len(nums) <= 64, "nums 长度应在 0 到 64 之间。")
    for item in nums:
        data.check(-1000000 <= item and item <= 1000000, "nums 每个值应在 -1000000 至 1000000 之间。")
    return s.exchange(nums)
