class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def checkSubarraySum(self, nums: list[int], k: int) -> bool:  # @5
        available = set()  # @6
        previous = 0  # @7
        for x in nums:  # @8
            current = (previous + x) % k  # @9
            if current in available:  # @10
                return True  # @11
            available.add(previous)  # @13
            previous = current  # @14
        return False  # @16
# %%
def solve(data, s):
    nums = data.ints()
    k = data.num()
    data.check(0 <= len(nums) and len(nums) <= 64, "nums 长度应在 0 到 64 之间。")
    for item in nums:
        data.check(0 <= item and item <= 1000000, "nums 每个值应在 0 至 1000000 之间。")
    data.check(1 <= k and k <= 2147483647, "k 取值为 1 至 2147483647。")
    return s.checkSubarraySum(nums, k)
