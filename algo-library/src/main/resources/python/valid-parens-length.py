class Solution:  # @4 把解法和辅助方法放在同一类中。
    def longestValidParentheses(self, s: str) -> int:  # @5
        dp = [0] * len(s)  # @6
        best = 0  # @7
        for i in range(1, len(s)):  # @8
            if s[i] != ')':  # @9
                continue  # @- 跳过本轮剩余代码，进入下一轮。
            inside = dp[i - 1]  # @10
            j = i - inside - 1  # @11
            if j >= 0 and s[j] == '(':  # @12
                before = dp[j - 1] if j > 0 else 0  # @13
                dp[i] = before + 2 + inside  # @14
                best = max(best, dp[i])  # @15
            else:  # @16
                dp[i] = 0  # @17
        return best  # @20
# %%
def solve(data, s):
    text = data.line()
    data.check(re.fullmatch('[()]{0,80}', text), '仅接受至多 80 个圆括号')
    return s.longestValidParentheses(text)
