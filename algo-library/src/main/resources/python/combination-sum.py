class Solution:  # @4 把解法和辅助方法放在同一类中。
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:  # @5
        candidates.sort()  # @6
        ans = []  # @7
        self.dfs(candidates, 0, target, [], ans)  # @8
        return ans  # @9

    def dfs(self, a: list[int], start: int, remain: int, path: list[int], ans: list[list[int]]) -> None:  # @12
        if remain == 0:  # @13
            ans.append(list(path))  # @14
            return  # @15
        for i in range(start, len(a)):  # @17
            if a[i] > remain:  # @18
                break  # @19
            path.append(a[i])  # @21
            self.dfs(a, i, remain - a[i], path, ans)  # @22
            path.pop()  # @23
        return  # @25
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) <= 6 and all(x > 0 for x in a) and len(set(a)) == len(a), '请输入至多 6 个互不相同的正数')
    return s.combinationSum(a, data.range(data.num(), 0, 12))
