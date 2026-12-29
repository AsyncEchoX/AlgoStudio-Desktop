class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def combinationSum2(self, nums: list[int], target: int) -> list[list[int]]:  # @5
        nums.sort()  # @6
        path = []  # @7
        ans = []  # @8
        self.dfs(nums, 0, target, path, ans)  # @9
        return ans  # @10

    def dfs(self, nums: list[int], pos: int, remain: int, path: list[int], ans: list[list[int]]) -> None:  # @13
        if remain == 0:  # @14
            ans.append(path.copy())  # @15
            return  # @16
        if pos == len(nums) or nums[pos] > remain:  # @18
            return  # @19
        end = pos + 1  # @21
        while end < len(nums) and nums[end] == nums[pos]:  # @22
            end += 1  # @23
        take = min(end - pos, remain // nums[pos])  # @25
        for i in range(take):  # @26
            path.append(nums[pos])  # @27
        for count in range(take, -1, -1):  # @29
            self.dfs(nums, end, remain - count * nums[pos], path, ans)  # @30
            if count > 0:  # @31
                path.pop()  # @32
        return  # @35
# %%
def solve(data, s):
    nums = data.ints()
    target = data.num()
    data.check(0 <= len(nums) and len(nums) <= 10, "nums 长度应在 0 到 10 之间。")
    for item in nums:
        data.check(1 <= item and item <= 100, "nums 每个值应在 1 至 100 之间。")
    data.check(0 <= target and target <= 100, "target 取值为 0 至 100。")
    return s.combinationSum2(nums, target)
