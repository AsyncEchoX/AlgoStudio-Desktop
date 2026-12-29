class Solution:  # @4 封装本题解法。
    def longestStrChain(self, words: list[str]) -> int:  # @5
        n = len(words)  # @6
        order = words.copy()  # @7
        order.sort(key=len)  # @8
        best = 1  # @9
        dp = [0] * (n)  # @10
        for i in range(0, n):  # @11
            w = order[i]  # @12
            dp[i] = 1  # @13
            for j in range(0, i):  # @14
                a = order[j]  # @15
                if len(a) + 1 == len(w):  # @16
                    p = 0  # @17
                    for k in range(0, len(w)):  # @18
                        if p < len(a) and a[p] == w[k]:  # @19
                            p += 1  # @20
                    if p == len(a):  # @23
                        dp[i] = max(dp[i], dp[j] + 1)  # @24
            best = max(best, dp[i])  # @28
        return best  # @30
# %%
def solve(data, s):
    a = data.words()
    data.range(len(a),1,18)
    for w in a:
        data.range(len(w),1,12)
        data.check(all('a' <= ch <= 'z' for ch in w),"请检查单词字符。")
    return s.longestStrChain(a)
