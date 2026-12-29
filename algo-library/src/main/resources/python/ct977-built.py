class Solution:  # @4 封装本题解法。
    def longestWord(self, words: list[str]) -> str:  # @5
        n = len(words)  # @6
        best = ""  # @7
        ordered = words.copy()  # @8
        ordered.sort()  # @9
        built = set()  # @10
        built.add("")  # @11
        for i in range(0, n):  # @12
            word = ordered[i]  # @13
            prefix = word[:-1]  # @14
            if prefix in built:  # @15
                built.add(word)  # @16
                if len(word) > len(best):  # @17
                    best = word  # @18
        return best  # @22
# %%
def solve(data, s):
    a = data.words()
    data.range(len(a),1,32)
    for w in a:
        data.range(len(w),1,16)
        data.check(all('a' <= ch <= 'z' for ch in w),"请检查单词字符。")
    return s.longestWord(a)
