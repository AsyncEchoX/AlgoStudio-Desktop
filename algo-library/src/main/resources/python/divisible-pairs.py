class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def subarraysDivByK(self, nums: list[int], k: int) -> int:  # @5
        prefix = [0] * (len(nums) + 1)  # @6
        for i in range(len(nums)):  # @7
            prefix[i + 1] = ((prefix[i] + nums[i]) % k + k) % k  # @8
        prefix.sort()  # @10
        start = 0  # @11
        total = 0  # @12
        while start < len(prefix):  # @13
            end = start + 1  # @14
            while end < len(prefix) and prefix[end] == prefix[start]:  # @15
                end += 1  # @16
            count = end - start  # @18
            total += count * (count - 1) // 2  # @19
            start = end  # @20
        return total  # @22
# %%
def solve(data, s):
    nums = data.ints()
    k = data.num()
    data.check(0 <= len(nums) and len(nums) <= 64, "nums 长度应在 0 到 64 之间。")
    for item in nums:
        data.check(-1000000 <= item and item <= 1000000, "nums 每个值应在 -1000000 至 1000000 之间。")
    data.check(1 <= k and k <= 1000000, "k 取值为 1 至 1000000。")
    return s.subarraysDivByK(nums, k)
