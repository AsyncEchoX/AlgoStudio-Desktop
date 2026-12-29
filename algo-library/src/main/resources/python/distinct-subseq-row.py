class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def numDistinct(self, source: str, target: str) -> int:  # @5
        dp = [0] * (len(target) + 1)  # @6
        dp[0] = 1  # @7
        for i in range(len(source)):  # @8
            for j in range(min(len(target), i + 1), 0, -1):  # @9
                if source[i] == target[j - 1]:  # @10
                    dp[j] += dp[j - 1]  # @11
        return dp[len(target)]  # @15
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
