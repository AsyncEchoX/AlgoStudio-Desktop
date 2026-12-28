class Solution:  # @4 把解法和辅助方法放在同一类中。
    def permute(self, nums: list[int]) -> list[list[int]]:  # @5
        ans = []  # @6
        self.dfs(nums, 0, ans)  # @7
        return ans  # @8

    def dfs(self, a: list[int], pos: int, ans: list[list[int]]) -> None:  # @11
        if pos == len(a):  # @12
            ans.append(list(a))  # @13
            return  # @14
        for j in range(pos, len(a)):  # @16
            self.swap(a, pos, j)  # @17
            self.dfs(a, pos + 1, ans)  # @18
            self.swap(a, pos, j)  # @19
        return  # @21

    def swap(self, a: list[int], i: int, j: int) -> None:  # @24
        tmp = a[i]  # @25
        a[i] = a[j]  # @26
        a[j] = tmp  # @27
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) <= 5 and len(set(a)) == len(a), '请提供至多 5 个互不相同的整数')
    return s.permute(a)
