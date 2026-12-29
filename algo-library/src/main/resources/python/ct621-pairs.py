class Solution:  # @4 封装解法，每次处理一组独立输入。
    def wordPattern(self, pattern: str, words: list[str]) -> bool:  # @5
        n = len(pattern)  # @6
        if len(words) != n:  # @7
            return False  # @8
        for i in range(0, n):  # @10
            for j in range(0, i):  # @11
                sameLetter = pattern[i] == pattern[j]  # @12
                sameWord = words[i] == words[j]  # @13
                if sameLetter != sameWord:  # @14
                    return False  # @15
        return True  # @19
# %%
def solve(data, s):
    t, w = data.line(), data.words()
    data.check(re.fullmatch("[a-z]{1,40}", t) and 1 <= len(w) <= 16, "需要小写串和单词表。")
    for x in w: data.check(re.fullmatch("[a-z]{1,12}", x), "需要小写单词。")
    return s.wordPattern(t,w)
