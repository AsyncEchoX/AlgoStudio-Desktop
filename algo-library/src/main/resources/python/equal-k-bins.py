class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def canPartitionKSubsets(self, nums: list[int], k: int) -> bool:  # @5
        total = 0  # @6
        for x in nums:  # @7
            total += x  # @8
        if total % k != 0:  # @10
            return False  # @11
        nums.sort()  # @13
        buckets = [0] * k  # @14
        possible = self.allocate(nums, len(nums) - 1, buckets, total // k)  # @15
        return possible  # @16

    def allocate(self, nums: list[int], pos: int, buckets: list[int], goal: int) -> bool:  # @19
        if pos < 0:  # @20
            return True  # @21
        for i in range(len(buckets)):  # @23
            if buckets[i] + nums[pos] > goal:  # @24
                continue  # @25
            buckets[i] += nums[pos]  # @27
            ok = self.allocate(nums, pos - 1, buckets, goal)  # @28
            if ok:  # @29
                return True  # @30
            buckets[i] -= nums[pos]  # @32
            if buckets[i] == 0:  # @33
                break  # @34
        return False  # @37
# %%
def solve(data, s):
    nums = data.ints()
    k = data.num()
    data.check(1 <= len(nums) and len(nums) <= 9, "nums 长度应在 1 到 9 之间。")
    for item in nums:
        data.check(1 <= item and item <= 10000, "nums 每个值应在 1 至 10000 之间。")
    data.check(1 <= k and k <= len(nums), "子集个数应介于 1 与元素总数之间。")
    return s.canPartitionKSubsets(nums, k)
