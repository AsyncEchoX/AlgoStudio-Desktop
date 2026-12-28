class Solution:  # @4 把解法和辅助方法放在同一类中。
    def subsets(self, nums: list[int]) -> list[list[int]]:  # @5
        ans = []  # @6
        self.dfs(nums, 0, [], ans)  # @7
        return ans  # @8

    def dfs(self, nums: list[int], start: int, path: list[int], ans: list[list[int]]) -> None:  # @11
        ans.append(list(path))  # @12
        for i in range(start, len(nums)):  # @13
            path.append(nums[i])  # @14
            self.dfs(nums, i + 1, path, ans)  # @15
            path.pop()  # @16
        return  # @18
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) <= 7 and len(set(a)) == len(a), '请提供至多 7 个互不相同的整数')
    return s.subsets(a)
