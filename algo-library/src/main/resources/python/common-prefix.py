class Solution:  # @4 把解法和辅助方法放在同一类中。
    def longestCommonPrefix(self, words: list[str]) -> str:  # @5
        if len(words) == 0:  # @6
            return ''  # @7
        base = words[0]  # @9
        if len(words) == 1:  # @10
            return base  # @11
        for col in range(len(base)):  # @13
            ch = base[col]  # @14
            for i in range(1, len(words)):  # @15
                s = words[i]  # @16
                if col == len(s) or s[col] != ch:  # @17
                    return base[:col]  # @18
        return base  # @22
# %%
def solve(data, s):
    a = data.words()
    data.check(len(a) <= 32, '最多 32 个单词')
    for i in range(len(a)):
        if a[i] == '""':
            a[i] = ''
        data.check(re.fullmatch('[a-z]{0,80}', a[i]), '每项限 80 个小写字母')
    return s.longestCommonPrefix(a)
