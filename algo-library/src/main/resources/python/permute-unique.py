class Solution:  # @4 把解法和辅助方法放在同一类中。
    def permuteUnique(self, nums: list[int]) -> list[list[int]]:  # @5
        nums.sort()  # @6
        ans = []  # @7
        used = [False] * len(nums)  # @8
        self.dfs(nums, used, [], ans)  # @9
        return ans  # @10

    def dfs(self, a: list[int], used: list[bool], path: list[int], ans: list[list[int]]) -> None:  # @13
        if len(path) == len(a):  # @14
            ans.append(list(path))  # @15
            return  # @16
        for i in range(len(a)):  # @18
            if used[i]:  # @19
                continue  # @- 跳过本轮剩余代码，进入下一轮。
            if i > 0 and a[i] == a[i - 1] and not used[i - 1]:  # @20
                continue  # @21
            used[i] = True  # @23
            path.append(a[i])  # @24
            self.dfs(a, used, path, ans)  # @25
            path.pop()  # @26
            used[i] = False  # @27
        return  # @29
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) <= 5, '全排列演示最多 5 项')
    return s.permuteUnique(a)
