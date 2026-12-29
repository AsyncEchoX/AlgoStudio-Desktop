class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def minimumLengthEncoding(self, words: list[str]) -> int:  # @5
        keep = set()  # @6
        for word in words:  # @7
            keep.add(word)  # @8
        for word in words:  # @10
            for i in range(1, len(word)):  # @11
                suffix = word[i:]  # @12
                keep.discard(suffix)  # @13
        total = 0  # @16
        for word in words:  # @17
            if word in keep:  # @18
                total += len(word) + 1  # @19
                keep.discard(word)  # @20
        return total  # @23
# %%
def solve(data, s):
    words = data.words()
    data.check(len(words) <= 14, "至多 14 个单词。")
    totalIn = 0
    for wordIn in words:
        totalIn += len(wordIn)
        data.check(totalIn <= 72 and (1 <= len(wordIn) and len(wordIn) <= 14), "单词须非空，最长 14 个字母，总长至多 72。")
        for chIn in wordIn:
            data.check('a' <= chIn and chIn <= 'z', "只允许小写英文字母。")
    return s.minimumLengthEncoding(words)
