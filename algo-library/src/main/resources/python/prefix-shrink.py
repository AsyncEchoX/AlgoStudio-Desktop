class Solution:  # @4 把解法和辅助方法放在同一类中。
    def longestCommonPrefix(self, words: list[str]) -> str:  # @5
        if len(words) == 0:  # @6
            return ''  # @7
        span = len(words[0])  # @9
        i = 1  # @- 跳过下标 0，从下一项开始检查。
        while i < len(words) and span > 0:  # @10
            word = words[i]  # @11
            j = 0  # @12
            while j < span and j < len(word) and words[0][j] == word[j]:  # @13
                j += 1  # @14
            span = j  # @16
            i += 1  # @- 更新 i，供下一步使用。
        return words[0][:span]  # @18
# %%
def solve(data, s):
    a = data.words()
    data.check(len(a) <= 32, '最多 32 个单词')
    for i in range(len(a)):
        if a[i] == '""':
            a[i] = ''
        data.check(re.fullmatch('[a-z]{0,80}', a[i]), '每项限 80 个小写字母')
    return s.longestCommonPrefix(a)
