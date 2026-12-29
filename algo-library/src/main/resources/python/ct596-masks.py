class Solution:  # @4 封装本题解法。
    def maxProduct(self, words: list[str]) -> int:  # @5
        n = len(words)  # @6
        best = 0  # @7
        mask = [0] * n  # @8
        for i in range(n):  # @9
            for k in range(len(words[i])):  # @10
                letter = ord(words[i][k]) - ord('a')  # @11
                mask[i] |= 1 << letter  # @12
        for i in range(n):  # @15
            for j in range(i + 1, n):  # @16
                if (mask[i] & mask[j]) == 0:  # @17
                    product = len(words[i]) * len(words[j])  # @18
                    best = max(best, product)  # @19
        return best  # @23
# %%
def solve(data, s):
    a = data.words()
    data.range(len(a),2,12)
    for w in a:
        data.check(1 <= len(w) <= 12 and all('a' <= c <= 'z' for c in w), '每个单词应由 1 至 12 个小写字母组成。')
    return s.maxProduct(a)
