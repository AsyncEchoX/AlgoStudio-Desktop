class Solution:  # @4 把解法和辅助方法放在同一类中。
    def longestCommonPrefix(self, words: list[str]) -> str:  # @5
        if len(words) == 0:  # @6
            return ''  # @7
        words.sort()  # @9
        first, last = words[0], words[len(words) - 1]  # @10
        k = 0  # @11
        while k < len(first) and k < len(last) and first[k] == last[k]:  # @12
            k += 1  # @13
        return first[:k]  # @15
# %%
def solve(data, s):
    a = data.words()
    data.check(len(a) <= 32, '最多 32 个单词')
    for i in range(len(a)):
        if a[i] == '""':
            a[i] = ''
        data.check(re.fullmatch('[a-z]{0,80}', a[i]), '每项限 80 个小写字母')
    return s.longestCommonPrefix(a)
