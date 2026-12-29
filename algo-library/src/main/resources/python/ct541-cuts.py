class Solution:  # @4 封装本题解法。
    def longestWord(self, words: list[str]) -> str:  # @5
        lexicon = set(words)  # @6
        best = ""  # @7
        for i in range(len(words)):  # @8
            w = words[i]  # @9
            n = len(w)  # @10
            found = False  # @11
            for mask in range(1, 1 << (n - 1)):  # @12
                start = 0  # @13
                valid = True  # @14
                for end in range(1, n + 1):  # @15
                    if end == n or (mask & (1 << (end - 1))) != 0:  # @16
                        part = w[start:end]  # @17
                        if part not in lexicon:  # @18
                            valid = False  # @19
                            break  # @20
                        start = end  # @22
                if valid:  # @25
                    found = True  # @26
                    break  # @27
            if found:  # @30
                if n > len(best) or (n == len(best) and w < best):  # @31
                    best = w  # @32
        return best  # @36
# %%
def solve(data, s):
    a = data.words()
    data.range(len(a), 1, 10)
    for w in a:
        data.check(1 <= len(w) <= 8 and all('a' <= ch <= 'z' for ch in w), '单词应由一到八个小写字母组成。')
    return s.longestWord(a)
