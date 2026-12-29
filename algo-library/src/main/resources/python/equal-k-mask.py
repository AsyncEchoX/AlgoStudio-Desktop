class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def canPartitionKSubsets(self, nums: list[int], k: int) -> bool:  # @5
        total = 0  # @6
        for x in nums:  # @7
            total += x  # @8
        if total % k != 0:  # @10
            return False  # @11
        goal = total // k  # @13
        failed = [False] * (1 << len(nums))  # @14
        success = self.fillGroup(nums, goal, 0, 0, failed)  # @15
        return success  # @16

    def fillGroup(self, nums: list[int], goal: int, mask: int, used: int, failed: list[bool]) -> bool:  # @19
        if mask == len(failed) - 1:  # @20
            return True  # @21
        if failed[mask]:  # @23
            return False  # @24
        for i in range(len(nums)):  # @26
            bit = 1 << i  # @27
            unavailable = (mask & bit) != 0 or used + nums[i] > goal  # @28
            if unavailable:  # @29
                continue  # @30
            after = (used + nums[i]) % goal  # @32
            ok = self.fillGroup(nums, goal, mask | bit, after, failed)  # @33
            if ok:  # @34
                return True  # @35
        failed[mask] = True  # @38
        return False  # @39
# %%
def solve(data, s):
    nums = data.ints()
    k = data.num()
    data.check(1 <= len(nums) and len(nums) <= 9, "nums 长度应在 1 到 9 之间。")
    for item in nums:
        data.check(1 <= item and item <= 10000, "nums 每个值应在 1 至 10000 之间。")
    data.check(1 <= k and k <= len(nums), "子集个数应介于 1 与元素总数之间。")
    return s.canPartitionKSubsets(nums, k)
