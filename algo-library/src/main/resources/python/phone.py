class Solution:  # @4 把解法和辅助方法放在同一类中。
    def __init__(self):  # @- 初始化当前实例的独立状态。
        self.map = ['', '', 'abc', 'def', 'ghi', 'jkl', 'mno', 'pqrs', 'tuv', 'wxyz']  # @5

    def letterCombinations(self, digits: str) -> list[str]:  # @8
        ans = []  # @9
        if digits:  # @10
            self.dfs(digits, 0, ['\0'] * len(digits), ans)  # @11
        return ans  # @13

    def dfs(self, digits: str, i: int, path: list[str], ans: list[str]) -> None:  # @16
        if i == len(digits):  # @17
            ans.append(''.join(path))  # @18
            return  # @19
        letters = self.map[ord(digits[i]) - ord('0')]  # @21
        for ch in letters:  # @22
            path[i] = ch  # @23
            self.dfs(digits, i + 1, path, ans)  # @24
        return  # @26
# %%
def solve(data, s):
    digits = data.line()
    data.check(re.fullmatch('[2-9]{0,3}', digits), '仅支持 2～9，最多 3 位')
    return s.letterCombinations(digits)
