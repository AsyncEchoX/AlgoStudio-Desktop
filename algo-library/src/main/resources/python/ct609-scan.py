class Solution:  # @4 封装解法，每次处理一组独立输入。
    def numMatchingSubseq(self, text: str, words: list[str]) -> int:  # @5
        n = len(text)  # @6
        total = 0  # @7
        for word in words:  # @8
            matched = 0  # @9
            size = len(word)  # @10
            for i in range(0, n):  # @11
                if matched < size and text[i] == word[matched]:  # @12
                    matched += 1  # @13
            if matched == size:  # @16
                total += 1  # @17
        return total  # @20
# %%
def solve(data, s):
    t, w = data.line(), data.words()
    data.check(re.fullmatch("[a-z]{1,40}", t) and 1 <= len(w) <= 16, "需要小写串和单词表。")
    for x in w: data.check(re.fullmatch("[a-z]{1,12}", x), "需要小写单词。")
    return s.numMatchingSubseq(t,w)
