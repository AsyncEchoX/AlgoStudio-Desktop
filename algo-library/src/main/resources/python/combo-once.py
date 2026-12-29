class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def combinationSum2(self, nums: list[int], target: int) -> list[list[int]]:  # @5
        nums.sort()  # @6
        path = []  # @7
        ans = []  # @8
        self.choose(nums, 0, target, path, ans)  # @9
        return ans  # @10

    def choose(self, nums: list[int], start: int, remain: int, path: list[int], ans: list[list[int]]) -> None:  # @13
        if remain == 0:  # @14
            ans.append(path.copy())  # @15
            return  # @16
        for i in range(start, len(nums)):  # @18
            if nums[i] > remain:  # @19
                break  # @20
            if i > start and nums[i] == nums[i - 1]:  # @22
                continue  # @23
            path.append(nums[i])  # @25
            self.choose(nums, i + 1, remain - nums[i], path, ans)  # @26
            path.pop()  # @27
        return  # @29
# %%
def solve(data, s):
    nums = data.ints()
    target = data.num()
    data.check(0 <= len(nums) and len(nums) <= 10, "nums 长度应在 0 到 10 之间。")
    for item in nums:
        data.check(1 <= item and item <= 100, "nums 每个值应在 1 至 100 之间。")
    data.check(0 <= target and target <= 100, "target 取值为 0 至 100。")
    return s.combinationSum2(nums, target)
