class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def subarraysDivByK(self, nums: list[int], k: int) -> int:  # @5
        freq = {}  # @6
        freq[0] = 1  # @7
        remain = 0  # @8
        total = 0  # @9
        for x in nums:  # @10
            remain = ((remain + x) % k + k) % k  # @11
            count = freq.get(remain, 0)  # @12
            total += count  # @13
            freq[remain] = count + 1  # @14
        return total  # @16
# %%
def solve(data, s):
    nums = data.ints()
    k = data.num()
    data.check(0 <= len(nums) and len(nums) <= 64, "nums 长度应在 0 到 64 之间。")
    for item in nums:
        data.check(-1000000 <= item and item <= 1000000, "nums 每个值应在 -1000000 至 1000000 之间。")
    data.check(1 <= k and k <= 1000000, "k 取值为 1 至 1000000。")
    return s.subarraysDivByK(nums, k)
