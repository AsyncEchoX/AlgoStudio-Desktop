class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def maxSubArrayLen(self, nums: list[int], k: int) -> int:  # @5
        earliest = {}  # @6
        earliest[0] = 0  # @7
        prefix = 0  # @8
        best = 0  # @9
        for i in range(len(nums)):  # @10
            prefix += nums[i]  # @11
            need = prefix - k  # @12
            if need in earliest:  # @13
                best = max(best, i + 1 - earliest[need])  # @14
            if prefix not in earliest:  # @16
                earliest[prefix] = i + 1  # @17
        return best  # @20
# %%
def solve(data, s):
    nums = data.ints()
    k = data.num()
    data.check(0 <= len(nums) and len(nums) <= 48, "nums 长度应在 0 到 48 之间。")
    for item in nums:
        data.check(-1000000 <= item and item <= 1000000, "nums 每个值应在 -1000000 至 1000000 之间。")
    data.check(-100000000 <= k and k <= 100000000, "k 取值为 -100000000 至 100000000。")
    return s.maxSubArrayLen(nums, k)
