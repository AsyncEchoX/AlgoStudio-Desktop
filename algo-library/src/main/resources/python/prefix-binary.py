class Solution:  # @4 把解法和辅助方法放在同一类中。
    def longestCommonPrefix(self, words: list[str]) -> str:  # @5
        if len(words) == 0:  # @6
            return ''  # @7
        lo, hi = 0, len(words[0])  # @9
        for word in words:  # @10
            hi = min(hi, len(word))  # @11
        while lo < hi:  # @13
            k = lo + (hi - lo + 1) // 2  # @14
            ok = True  # @15
            i = 1  # @- 跳过下标 0，从下一项开始检查。
            while i < len(words) and ok:  # @16
                word = words[i]  # @17
                for j in range(k):  # @18
                    if word[j] != words[0][j]:  # @19
                        ok = False  # @20
                        break  # @21
                i += 1  # @- 更新 i，供下一步使用。
            if ok:  # @25
                lo = k  # @26
            else:  # @27
                hi = k - 1  # @28
        return words[0][:lo]  # @31
# %%
def solve(data, s):
    a = data.words()
    data.check(len(a) <= 32, '最多 32 个单词')
    for i in range(len(a)):
        if a[i] == '""':
            a[i] = ''
        data.check(re.fullmatch('[a-z]{0,80}', a[i]), '每项限 80 个小写字母')
    return s.longestCommonPrefix(a)
