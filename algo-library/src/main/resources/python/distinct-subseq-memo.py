class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def numDistinct(self, source: str, target: str) -> int:  # @5
        memo = [[0] * (len(target) + 1) for _ in range(len(source) + 1)]  # @6
        for i in range(len(memo)):  # @7
            memo[i][:] = [-1] * len(memo[i])  # @8
        total = self.countWays(source, target, 0, 0, memo)  # @10
        return total  # @11

    def countWays(self, source: str, target: str, i: int, j: int, memo: list[list[int]]) -> int:  # @14
        if j == len(target):  # @15
            return 1  # @16
        if len(source) - i < len(target) - j:  # @18
            return 0  # @19
        if memo[i][j] >= 0:  # @21
            return memo[i][j]  # @22
        count = self.countWays(source, target, i + 1, j, memo)  # @24
        if source[i] == target[j]:  # @25
            count += self.countWays(source, target, i + 1, j + 1, memo)  # @26
        memo[i][j] = count  # @28
        return count  # @29
# %%
def solve(data, s):
    source = data.line()
    target = data.line()
    data.check(0 <= len(source) and len(source) <= 32, "source 长度应在 0 到 32 之间。")
    for symbol in source:
        data.check(32 <= ord(symbol) and ord(symbol) <= 126, "请对照题目限定的字符范围输入。")
    data.check(0 <= len(target) and len(target) <= 32, "target 长度应在 0 到 32 之间。")
    for symbol in target:
        data.check(32 <= ord(symbol) and ord(symbol) <= 126, "请对照题目限定的字符范围输入。")
    return s.numDistinct(source, target)
