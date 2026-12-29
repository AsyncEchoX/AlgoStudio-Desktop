class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def isInterleave(self, a: str, b: str, target: str) -> bool:  # @5
        if len(a) + len(b) != len(target):  # @6
            return False  # @7
        if len(a) < len(b):  # @9
            result = self.fillRow(b, a, target)  # @10
            return result  # @11
        result = self.fillRow(a, b, target)  # @13
        return result  # @14

    def fillRow(self, first: str, second: str, target: str) -> bool:  # @17
        dp = [False] * (len(second) + 1)  # @18
        dp[0] = True  # @19
        for i in range(len(first) + 1):  # @20
            for j in range(len(second) + 1):  # @21
                if i == 0 and j == 0:  # @22
                    continue  # @23
                ch = target[i + j - 1]  # @25
                up = i > 0 and dp[j] and first[i - 1] == ch  # @26
                left = j > 0 and dp[j - 1] and second[j - 1] == ch  # @27
                dp[j] = up or left  # @28
        return dp[len(second)]  # @31
# %%
def solve(data, s):
    a = data.line()
    b = data.line()
    target = data.line()
    data.check(0 <= len(a) and len(a) <= 20, "a 长度应在 0 到 20 之间。")
    for symbol in a:
        data.check(32 <= ord(symbol) and ord(symbol) <= 126, "请对照题目限定的字符范围输入。")
    data.check(0 <= len(b) and len(b) <= 20, "b 长度应在 0 到 20 之间。")
    for symbol in b:
        data.check(32 <= ord(symbol) and ord(symbol) <= 126, "请对照题目限定的字符范围输入。")
    data.check(0 <= len(target) and len(target) <= 40, "target 长度应在 0 到 40 之间。")
    for symbol in target:
        data.check(32 <= ord(symbol) and ord(symbol) <= 126, "请对照题目限定的字符范围输入。")
    return s.isInterleave(a, b, target)
