class Solution:  # @4 封装本题解法。
    def longestStrChain(self, words: list[str]) -> int:  # @5
        n = len(words)  # @6
        order = words.copy()  # @7
        order.sort(key=len)  # @8
        best = 1  # @9
        chain = {}  # @10
        for i in range(0, n):  # @11
            w = order[i]  # @12
            cur = 1  # @13
            for j in range(0, len(w)):  # @14
                prev = w[:j] + w[j + 1:]  # @15
                old = chain.get(prev, 0)  # @16
                cur = max(cur, old + 1)  # @17
            chain[w] = cur  # @19
            best = max(best, cur)  # @20
        return best  # @22
# %%
def solve(data, s):
    a = data.words()
    data.range(len(a),1,18)
    for w in a:
        data.range(len(w),1,12)
        data.check(all('a' <= ch <= 'z' for ch in w),"请检查单词字符。")
    return s.longestStrChain(a)
