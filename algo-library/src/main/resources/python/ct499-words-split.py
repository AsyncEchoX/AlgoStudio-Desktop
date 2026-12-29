class Solution:  # @4 把解法和辅助方法放在同一类中。
    def reverseWords(self, s: str) -> str:  # @5
        words = []  # @6
        start = 0  # @7
        for i in range(len(s) + 1):  # @8
            if i == len(s) or s[i] == ' ':  # @9
                if start < i:  # @10
                    words.append(s[start:i])  # @11
                start = i + 1  # @13
        ans = []  # @16
        for i in range(len(words) - 1, -1, -1):  # @17
            if len(ans) > 0:  # @18
                ans.append(' ')  # @19
            ans.append(words[i])  # @21
        return ''.join(ans)  # @23
# %%
def solve(data, s):
    x = data.line()
    data.check(len(x) <= 128, '句子最多 128 个编码单元')
    return s.reverseWords(x)
