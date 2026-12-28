class Solution:  # @4 把解法和辅助方法放在同一类中。
    def partition(self, s: str) -> list[list[str]]:  # @5
        n = len(s)  # @6
        pal = [[False] * n for _ in range(n)]  # @7
        for i in range(n - 1, -1, -1):  # @8
            for j in range(i, n):  # @9
                pal[i][j] = s[i] == s[j] and (j - i < 2 or pal[i + 1][j - 1])  # @10
        ans = []  # @13
        self.dfs(s, 0, pal, [], ans)  # @14
        return ans  # @15

    def dfs(self, s: str, start: int, pal: list[list[bool]], path: list[str], ans: list[list[str]]) -> None:  # @18
        if start == len(s):  # @19
            ans.append(list(path))  # @20
            return  # @21
        for end in range(start, len(s)):  # @23
            if not pal[start][end]:  # @24
                continue  # @- 跳过本轮剩余代码，进入下一轮。
            path.append(s[start:end + 1])  # @25
            self.dfs(s, end + 1, pal, path, ans)  # @26
            path.pop()  # @27
        return  # @29
# %%
def solve(data, s):
    s0 = data.line()
    data.check(len(s0) <= 7 and len(s0.encode('utf-16-le')) // 2 == len(s0), '最多 7 个单 UTF-16 单元字符')
    return s.partition(s0)
