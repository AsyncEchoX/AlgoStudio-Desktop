class Solution:  # @4 把解法和辅助方法放在同一类中。
    def combine(self, n: int, k: int) -> list[list[int]]:  # @5
        ans = []  # @6
        path = []  # @7
        self.dfs(1, n, k, path, ans)  # @8
        return ans  # @9

    def dfs(self, start: int, n: int, k: int, path: list[int], ans: list[list[int]]) -> None:  # @12,13
        need = k - len(path)  # @14
        if need == 0:  # @15
            ans.append(list(path))  # @16
            return  # @17
        for x in range(start, n + 1):  # @19
            if n - x + 1 < need:  # @20
                break  # @21
            path.append(x)  # @23
            self.dfs(x + 1, n, k, path, ans)  # @24
            path.pop()  # @25
        return  # @27
# %%
def solve(data, s):
    n = data.range(data.num(), 0, 8)
    k = data.range(data.num(), 0, n)
    return s.combine(n, k)
