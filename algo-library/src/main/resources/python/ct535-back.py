class Solution:  # @4 封装本题解法。
    def lengthOfLastWord(self, s: str) -> int:  # @5
        end = len(s)  # @6
        while end > 0 and s[end - 1] == ' ':  # @7
            end -= 1  # @8
        start = end  # @10
        while start > 0 and s[start - 1] != ' ':  # @11
            start -= 1  # @12
        return end - start  # @14
# %%
def solve(data, s):
    a = data.line()
    data.check(1 <= len(a) <= 120 and a.strip() and all(ch == ' ' or 'a' <= ch <= 'z' or 'A' <= ch <= 'Z' for ch in a), '请输入含字母的英文文本。')
    return s.lengthOfLastWord(a)
