class Solution:  # @4 封装本题解法。
    def longestWord(self, words: list[str]) -> str:  # @5
        lexicon = set(words)  # @6
        best = ""  # @7
        for i in range(len(words)):  # @8
            w = words[i]  # @9
            n = len(w)  # @10
            ok = [False] * (n + 1)  # @11
            ok[0] = True  # @12
            for end in range(1, n + 1):  # @13
                for start in range(end):  # @14
                    if ok[start] and end - start < n:  # @15
                        part = w[start:end]  # @16
                        if part in lexicon:  # @17
                            ok[end] = True  # @18
                            break  # @19
            if ok[n]:  # @24
                if n > len(best) or (n == len(best) and w < best):  # @25
                    best = w  # @26
        return best  # @30
# %%
def solve(data, s):
    a = data.words()
    data.range(len(a), 1, 10)
    for w in a:
        data.check(1 <= len(w) <= 8 and all('a' <= ch <= 'z' for ch in w), '单词应由一到八个小写字母组成。')
    return s.longestWord(a)
