class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def search(self, nums: list[int], target: int) -> int:  # @5
        total = 0  # @6
        for x in nums:  # @7
            if x > target:  # @8
                break  # @9
            if x == target:  # @11
                total += 1  # @12
        return total  # @15
# %%
def solve(data, s):
    nums = data.ints()
    target = data.num()
    data.check(len(nums) <= 80, "数组最多 80 项。")
    for z in range(1, len(nums)):
        data.check(nums[z - 1] <= nums[z], "输入需要非递减。")
    return s.search(nums, target)
