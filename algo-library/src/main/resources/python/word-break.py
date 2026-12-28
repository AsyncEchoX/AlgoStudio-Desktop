class Solution:  # @4 把解法和辅助方法放在同一类中。
    def wordBreak(self, s: str, wordDict: list[str]) -> bool:  # @5
        n = len(s)  # @6
        dp = [False] * (n + 1)  # @7
        prev = [0] * (n + 1)  # @8
        dp[0] = True  # @9
        for i in range(1, n + 1):  # @10
            for w in wordDict:  # @11
                j = i - len(w)  # @12
                if j < 0:  # @13
                    continue  # @- 跳过本轮剩余代码，进入下一轮。
                if dp[j] and s.startswith(w, j):  # @14
                    dp[i] = True  # @15
                    prev[i] = j  # @16
                    break  # @17
        parts = []  # @21
        if dp[n]:  # @22
            i = n  # @- 把右侧计算结果保存到 i。
            while i > 0:  # @23
                parts.append(s[prev[i]:i])  # @24
                i = prev[i]  # @- 把右侧计算结果保存到 i。
            parts.reverse()  # @26
        return dp[n]  # @28
# %%
def solve(data, s):
    textValue = data.line()
    words = data.words()
    data.check(re.fullmatch('[a-z]{0,40}', textValue) and len(words) <= 16, '目标最多 40 个小写字母，字典最多 16 个词')
    for w in words:
        data.check(re.fullmatch('[a-z]{1,20}', w), '字典词需要 1～20 个小写字母')
    return s.wordBreak(textValue, list(words))
