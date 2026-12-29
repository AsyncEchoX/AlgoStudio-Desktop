class Solution:  # @4 封装本题解法。
    def maxProduct(self, words: list[str]) -> int:  # @5
        n = len(words)  # @6
        best = 0  # @7
        lists = [[0] * n for _ in range(26)]  # @8
        size = [0] * 26  # @9
        last = [0] * 26  # @10
        for i in range(n):  # @11
            for k in range(len(words[i])):  # @12
                c = ord(words[i][k]) - ord('a')  # @13
                if last[c] != i + 1:  # @14
                    lists[c][size[c]] = i  # @15
                    size[c] += 1  # @16
                    last[c] = i + 1  # @17
        for i in range(n):  # @21
            blocked = [0] * n  # @22
            seen = [0] * 26  # @23
            for k in range(len(words[i])):  # @24
                c = ord(words[i][k]) - ord('a')  # @25
                if seen[c] == 0:  # @26
                    seen[c] = 1  # @27
                    for j in range(size[c]):  # @28
                        blocked[lists[c][j]] = 1  # @29
            for j in range(i + 1, n):  # @33
                if blocked[j] == 0:  # @34
                    product = len(words[i]) * len(words[j])  # @35
                    best = max(best, product)  # @36
        return best  # @40
# %%
def solve(data, s):
    a = data.words()
    data.range(len(a),2,12)
    for w in a:
        data.check(1 <= len(w) <= 12 and all('a' <= c <= 'z' for c in w), '每个单词应由 1 至 12 个小写字母组成。')
    return s.maxProduct(a)
