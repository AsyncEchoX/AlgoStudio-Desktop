class Solution:  # @4 把解法和辅助方法放在同一类中。
    def generateParenthesis(self, n: int) -> list[str]:  # @5
        ans = []  # @6
        self.dfs(n, 0, 0, [], ans)  # @7
        return ans  # @8

    def dfs(self, n: int, open: int, close: int, path, ans: list[str]) -> None:  # @11
        if close == n:  # @12
            ans.append(''.join(path))  # @13
            return  # @14
        if open < n:  # @16
            path.append('(')  # @17
            self.dfs(n, open + 1, close, path, ans)  # @18
            path.pop()  # @19
        if close < open:  # @21
            path.append(')')  # @22
            self.dfs(n, open, close + 1, path, ans)  # @23
            path.pop()  # @24
        return  # @26
# %%
def solve(data, s):
    return s.generateParenthesis(data.range(data.num(), 1, 5))
