class Solution:  # @4 封装本题解法。
    def lengthOfLastWord(self, s: str) -> int:  # @5
        size = 0  # @6
        for i in range(len(s)):  # @7
            if s[i] != ' ':  # @8
                if i == 0 or s[i - 1] == ' ':  # @9
                    size = 0  # @10
                size += 1  # @12
        return size  # @15
# %%
def solve(data, s):
    a = data.line()
    data.check(1 <= len(a) <= 120 and a.strip() and all(ch == ' ' or 'a' <= ch <= 'z' or 'A' <= ch <= 'Z' for ch in a), '请输入含字母的英文文本。')
    return s.lengthOfLastWord(a)
