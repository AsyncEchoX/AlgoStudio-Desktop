class Solution:  # @4 把解法和辅助方法放在同一类中。
    def reverseWords(self, s: str) -> str:  # @5
        i = len(s)  # @6
        out = []  # @7
        while i > 0:  # @8
            while i > 0 and s[i - 1] == ' ':  # @9
                i -= 1  # @10
            end = i  # @12
            while i > 0 and s[i - 1] != ' ':  # @13
                i -= 1  # @14
            if i < end:  # @16
                if out:  # @17
                    out.append(' ')  # @18
                out.append(s[i:end])  # @20
        return ''.join(out)  # @23
# %%
def solve(data, s):
    x = data.line()
    data.check(len(x) <= 128, '句子最多 128 个编码单元')
    return s.reverseWords(x)
