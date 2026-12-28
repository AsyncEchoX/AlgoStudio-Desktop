class Solution:  # @4 把解法和辅助方法放在同一类中。
    def longestValidParentheses(self, s: str) -> int:  # @5
        n, best = len(s), 0  # @6
        for roundNo in range(2):  # @7
            left, right = 0, 0  # @8
            for k in range(n):  # @9
                i = k if roundNo == 0 else n - 1 - k  # @10
                if s[i] == '(':  # @11
                    left += 1  # @- 更新 left，供下一步使用。
                else:  # @- 前面的条件都不成立时，进入这个分支。
                    right += 1  # @12
                broken = right > left if roundNo == 0 else left > right  # @13
                if broken:  # @14
                    left = right = 0  # @15
                elif left == right:  # @16
                    best = max(best, left + right)  # @17
        return best  # @21
# %%
def solve(data, s):
    text = data.line()
    data.check(re.fullmatch('[()]{0,80}', text), '仅接受至多 80 个圆括号')
    return s.longestValidParentheses(text)
