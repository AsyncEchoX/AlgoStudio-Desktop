class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def minNumber(self, nums: list[int]) -> str:  # @5
        parts = []  # @6
        for x in nums:  # @7
            word = str(x)  # @8
            pos = len(parts)  # @9
            while pos > 0 and word + parts[pos - 1] < parts[pos - 1] + word:  # @10
                pos -= 1  # @11
            parts.insert(pos, word)  # @13
        if len(parts) == 1:  # @15
            return parts[0]  # @16
        return "".join(parts)  # @18
# %%
def solve(data, s):
    nums = data.ints()
    data.check(1 <= len(nums) and len(nums) <= 36, "nums 长度应在 1 到 36 之间。")
    for item in nums:
        data.check(0 <= item and item <= 2147483647, "nums 每个值应在 0 至 2147483647 之间。")
    return s.minNumber(nums)
