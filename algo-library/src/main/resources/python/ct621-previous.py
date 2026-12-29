class Solution:  # @4 封装解法，每次处理一组独立输入。
    def wordPattern(self, pattern: str, words: list[str]) -> bool:  # @5
        n = len(pattern)  # @6
        if len(words) != n:  # @7
            return False  # @8
        letters = {}  # @10
        terms = {}  # @11
        for i in range(0, n):  # @12
            ch = pattern[i]  # @13
            a = letters.get(ch, -1)  # @14
            b = terms.get(words[i], -1)  # @15
            if a != b:  # @16
                return False  # @17
            letters[ch] = i  # @19
            terms[words[i]] = i  # @20
        return True  # @22
# %%
def solve(data, s):
    t, w = data.line(), data.words()
    data.check(re.fullmatch("[a-z]{1,40}", t) and 1 <= len(w) <= 16, "需要小写串和单词表。")
    for x in w: data.check(re.fullmatch("[a-z]{1,12}", x), "需要小写单词。")
    return s.wordPattern(t,w)
