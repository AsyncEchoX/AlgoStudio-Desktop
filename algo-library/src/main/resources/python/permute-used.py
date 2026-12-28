class Solution:  # @4 把解法和辅助方法放在同一类中。
    def permute(self, a: list[int]) -> list[list[int]]:  # @5
        ans = []  # @6
        used = [False] * len(a)  # @7
        path = []  # @8
        self.dfs(a, used, path, ans)  # @9
        return ans  # @10

    def dfs(self, a: list[int], used: list[bool], path: list[int], ans: list[list[int]]) -> None:  # @12
        if len(path) == len(a):  # @13
            ans.append(list(path))  # @14
            return  # @15
        for i in range(len(a)):  # @17
            if used[i]:  # @18
                continue  # @- 跳过本轮剩余代码，进入下一轮。
            used[i] = True  # @19
            path.append(a[i])  # @20
            self.dfs(a, used, path, ans)  # @21
            path.pop()  # @22
            used[i] = False  # @23
        return  # @25
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) <= 5 and len(set(a)) == len(a), '请提供至多 5 个互不相同的整数')
    return s.permute(a)
