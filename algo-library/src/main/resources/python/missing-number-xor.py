class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def missingNumber(self, nums: list[int]) -> int:  # @5
        result = len(nums)  # @6
        for i in range(len(nums)):  # @7
            result ^= i ^ nums[i]  # @8
        return result  # @10
# %%
def solve(data, s):
    nums = data.ints()
    data.check(len(nums) <= 80, "长度不能超过 80。")
    seenIn = set()
    for vIn in nums:
        data.check((0 <= vIn and vIn <= len(nums)) and vIn not in seenIn, "请输入 0 到 n 中不重复的数字。")
        seenIn.add(vIn)
    return s.missingNumber(nums)
